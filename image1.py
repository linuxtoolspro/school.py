import cv2

import numpy as np

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("ERROR: Carmera could not be opened!")
    exit()

colors = {
    "Red": [
        (np.array([0,100, 100]), np.array([10, 255, 255])),
    ],
    "Green" :[
        (np.array([35, 60, 60]), np.array([85, 255, 255]))
    ],
    "Blue" : [
        (np.array([90, 80, 50]), np.array([130, 255, 255]))
    ],
    "Yellow" : [
        (np.array([20, 100, 100]), np.array([35, 255, 255]))
    ],
    "Orange": [
        (np.array([10, 100, 100]), np.array([20, 255, 255]))
    ],
    "Purple": [
        (np.array([130, 50, 50]), np.array([160, 255, 255]))
    ]
}

def detacted_color(hsv_roi):
    """Delet teh dominant supported color in an object region."""
    best_color = "Unknown"
    best_pixels = 0

    for color_name, ranges in colors.items():
        combined_mask = np.zeros(
            hsv_roi.shape[:2], dtype=np.uint8
        )

        for lower, upper in ranges:
            mask = cv2.inRange(hsv_roi, lower, upper)
            combined_mask = cv2.bitwise_or(
                combined_mask,
                mask
            )
        pixel_count = cv2.countNonZero(combined_mask)
        if pixel_count > best_pixels:
            best_pixels = pixel_count
            best_color = color_name
    total_pixel = hsv_roi.shape[0] * hsv_roi.shape[1]

    if total_pixel == 0 or best_pixels / total_pixel < 0.10:
        return "Unknown"
    return best_color


def detect_shape(countour):
    """Classify an object by approximating its contour."""
    perimetr = cv2.arcLength(countour, True)

    if perimetr == 0:
        return "Unknown"

    approx = cv2.approxPolyDP(
        countour, 0.04 * perimetr, True
    )

    corners = len(approx)

    if corners == 3:
        return "Triangle"
    
    elif corners == 4:
        x,y, w , h = cv2.boundingRect(approx)
        if h == 0:
            return "Unknown"

        ratio = w / float(h)

        if 0.90 <= ratio <= 1.10:
            return "Square"
        else:
            return "Rectangle"
    elif corners == 5:
        return "Pentagon"
    elif corners == 6:
        return "Hexagon"

    elif corners > 6:
        area = cv2.contourArea(countour)
        if area > 0:
            circularity = (
                4 * np.pi * area / (perimetr * perimetr)
            )

            if circularity > 0.75:
                return "Circle"

    return "Other"

while True:
    ret, frame = cap.read()

    if not ret:
        print("Could not read camera frame.")
        break

    blured = cv2.GaussianBlur(frame, (5,5), 0)

    hsv = cv2.cvtColor(blured, cv2.COLOR_BGR2HSV)

    combined_mask = np.zeros(
        frame.shape[:2], dtype=np.uint8
    )    

    for ranges in colors.values():
        for lower, upper  in ranges:
            color_mask = cv2.inRange(hsv, lower, upper)
            combined_mask = cv2.bitwise_or(
                combined_mask, 
                color_mask
            )    

    kernel = np.ones((5, 5), np.uint8)
    combined_mask = cv2.morphologyEx(
        combined_mask, cv2.MORPH_OPEN, kernel
    )
    combined_mask = cv2.morphologyEx(
            combined_mask, cv2.MORPH_CLOSE, kernel
    )

    conturs,_ = cv2.findContours(
        combined_mask,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )

    object_count = 0

    for contour in conturs:
        area = cv2.contourArea(contour)
        if area < 800:
            continue
        x,y, w, h = cv2.boundingRect(contour)
        rio_hsv = hsv[y:y + h, x:x + w]
        if rio_hsv.size == 0:
            continue

        color_name = detacted_color(rio_hsv)
        shape_name = detect_shape(contour)

        cv2.rectangle(
            frame,
            (x,y),
            (x + w , y + h),
            (0, 255, 0),
            2
        )

        label = f"{color_name} {shape_name}"

        cv2.putText(
            frame, label, (x, max(y - 10, 25)),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.56,
            (255, 255, 255),
            2
        )

        object_count += 1

    cv2.putText(
        frame,
        f"Objects: {object_count}",
        (20, 35),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.9,
        (0, 255, 255),
        2
    )

    cv2.imshow("Color and Shape Detection", frame)
    cv2.imshow("Detection Mask", combined_mask)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()



    
    