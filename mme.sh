#!/bin/bash

echo -e"
                                                                                
                                      ▄▄▄▄▄▄▄    ▄▄     ▄▄▄▄▄▄     ▄▄▄▄                                      
                                    █▀██▀▀▀   ▄█▀▀█▄  █▀ ██     ▄█▀▀███▄▄                  █▄               
                                      ██      ██  ██     ██     ██    ██             ▄    ▄██▄      ▄       
                                      ███▀    ██▀▀██     ██     ██    ██ ██ ██ ▄▀▀█▄ ████▄ ██ ██ ██ ███▄███▄
                                    ▄ ██    ▄ ██  ██     ██     ██  ▄ ██ ██ ██ ▄█▀██ ██ ██ ██ ██ ██ ██ ██ ██ 
                                    ▀██▀    ▀██▀  ▀█▄█ ▄▄██▄▄    ▀█████▄▄▀██▀█▄▀█▄██▄██ ▀█▄██▄▀██▀█▄██ ██ ▀█
                                                                      ▀█                                    
                                                                          
                                                                                            
                                                                                                                    " | lolcat  -a -d 3
sleep 2
echo -e "\e[36mInitializing Syatem...\e[0m"

for i in {1..100}; do
  printf "\r\e[32m[%-50s] %3d%%\e[0m" \
  "$(printf '﹈%.0s' $(seq 1 $((i/2))))" "$i"
  sleep 0.03
done

echo 
echo -e "\e[1;33m Done! \e[0m"
gnome-terminal --geometry=70x20+0+0 --title="show" -- bash -c "ps aux; exec bash"
gnome-terminal --geometry=70x20+360+180 --title="lynis" -- bash -c "lynis audit system; exec bash"
gnome-terminal --geometry=70x20+720+360 --title="logs" -- bash -c "journalctl -f; exec bash"
gnome-terminal --geometry=70x20+540+270 --title="HTOP" -- bash -c "htop; exec bash"
gnome-terminal --geometry=70x20+1200+690 --title="Cmatrix" -- bash -c "cmatrix; exec bash"
gnome-terminal --geometry=70x20+900+470 --title="TOP" -- bash -c "top; exec bash"
gnome-terminal --geometry=70x20+1100+580 --title="Hollywood" -- bash -c "hollywood; exec bash"


tmux new-session -d
tmux split-window -h
tmux split-window -v
tmux split-pane -t 0
tmux split-window -v
tmux split-pane -t 1
tmux split-window -v

tmux send-keys -t 0 "sudo ps aux" C-m
tmux send-keys -t 0 "sudo lynis audit system" C-m
tmux send-keys -t 0 "sudo hollywood" C-m
tmux send-keys -t 0 "sudo lynis --pentest" C-m
tmux send-keys -t 0 "sudo clamscan -r /home" C-m
tmux send-keys -t 0 "htop" C-m
tmux send-keys -t 0 "sudo journalctl -f" C-m
tmux send-keys -t 0 "top" C-m
tmux send keys -t 0 "sudo date" C-m
tmux send keys -t 0 "sudo uname -a" C-m

tmux attack




