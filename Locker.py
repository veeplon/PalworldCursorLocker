import pymem
import win32api, time
import win32con
import win32gui
is_menu_offsets = [0x090EEC00, 0x148, 0x850, 0x10, 0x2B8, 0x38, 0x178]
game_found = False
open_game_mes = False
display_width = win32api.GetSystemMetrics(win32con.SM_CXSCREEN)
display_height = win32api.GetSystemMetrics(win32con.SM_CYSCREEN)
opened_app = win32gui.GetWindowText(win32gui.GetForegroundWindow())
def is_menu_active(pm, clinet, offsets):
    try:
        first = pm.read_ulonglong(client +offsets[0])
        second = pm.read_ulonglong(first + offsets[1])
        trird = pm.read_ulonglong(second + offsets[2])
        fourth = pm.read_ulonglong(trird + offsets[3])
        fifth = pm.read_ulonglong(fourth + offsets[4])
        sixth = pm.read_ulonglong(fifth + offsets[5])
        return bool(pm.read_int(sixth + offsets[6]))
    except:
        return None
def is_game_started():
    try:
        pymem.Pymem("Palworld-Win64-Shipping.exe")
        return True
    except:
        return False
def is_game_active():
    if win32gui.GetWindowText(win32gui.GetForegroundWindow()).strip() == "Pal":
        return True
    else:
        return False
while True:
    if game_found == False:
        if is_game_started() == True:
            pm = pymem.Pymem("Palworld-Win64-Shipping.exe")
            client = pymem.process.module_from_name(pm.process_handle, "Palworld-Win64-Shipping.exe").lpBaseOfDll
            print("Процесс игры найден")
            game_found = True
        else:
            if open_game_mes == False:
                print("Поиск процесса игры")
                open_game_mes = True
    else:
        menu_opened = is_menu_active(pm, client, is_menu_offsets)
        if is_game_active() == True:
            if menu_opened == False:
                win32api.SetCursorPos((display_width // 2, display_height // 2))
        if menu_opened == None:
            if is_game_started() == False:
                print("Процесс игры потерян")
                game_found = False
    time.sleep(0.05)

