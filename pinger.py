import os
import time
StartMenuVariable = None
MenuVariable = True
#===================================================================
while MenuVariable :
    os.system('cls') 
    print("----------Меню----------\nВыберите и введите значение переменной \n1-пропинговка сервера \n2-soon \n3-закончить сессию ")
    StartMenuVariable = input("Ввод:") 
#===================================================================
    if StartMenuVariable == "1":
        os.system('cls') 
        Devices = {"Google": "8.8.8.8", "Роутер осн": "192.168.100.1", "Роутер комнт": "192.168.0.1"}
        print("=== Программа запущенна! ===")
        print(f"=== Мониторинг сети ({time.strftime('%H:%M:%S')}) ===")
        for name, ip in Devices.items():
                Response = os.system(f"ping -n 1 -w 500 {ip} > nul")
        if Response == 0:
                print(f"+ {name} ({ip}) — Стабильно онлайн")
        else:
                print(f"- {name} ({ip}) — Связи прервана!")
    input('Нажмите Enter, чтобы продолжить работу программы')
#===================================================================
    if StartMenuVariable == "3":
        MenuVariable = False


    
        
            
        
     
   
    

print("=============================")