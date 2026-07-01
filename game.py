#เกมเดารหัสผ่าน Python
print("ยินดีต้อนรับสู่เกมทายรหัสผ่าน") #Show title 
continue_game = input("คุณต้องการเล่นเกมหรือไม่? (ใช่/ไม่): ") #สร้างตัวแปรเพื่อรับค่าจากผู้ใช้
if continue_game.lower() == "ใช่": 
    password = "python123"
    attempts = 3

    while attempts > 0:
        guess = input("กรุณาเดารหัสผ่าน: ")
        if guess == password:
            print("ยินดีด้วย! คุณเดารหัสผ่านถูกต้อง!")
            break
        else:
            attempts -= 1
            print(f"รหัสผ่านไม่ถูกต้อง! คุณมี {attempts} ครั้งที่เหลือ.")
    else:
        print("คุณหมดโอกาสในการเดารหัสผ่านแล้ว. เกมจบลง.")