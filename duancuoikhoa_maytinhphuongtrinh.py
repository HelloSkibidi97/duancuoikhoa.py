from guizero import App, Text, TextBox, PushButton, Box
import math
app = App(title="Giải Phương Trình", width=400, height=350)
Text(app, text="Giải Phương Trình ax² + bx + c = 0", size=20, color="blue")
Text(app, text="(Nếu giải PT bậc nhất, hãy để a = 0)", size=15)
box = Box(app, layout="grid")
Text(box, text="Nhập a:", grid=[0,0])
a = TextBox(box, grid=[1,0])
Text(box, text="Nhập b:", grid=[0,1])
b = TextBox(box, grid=[1,1])
Text(box, text="Nhập c:", grid=[0,2])
c = TextBox(box, grid=[1,2])
Text(app, text="Kết quả:", size=17)
ketqua = Text(app, text="---")
def tinhtoan():
    try:          #try except dùng để bắt và xử lý lỗi
        so_a = float(a.value)
        so_b = float(b.value)
        so_c = float(c.value)
        if so_a == 0:
            if so_b == 0:           #pt bậc nhất  ax+b=0 (a!=0) ===>  x=-b/a
                ketqua.value = "Vô nghiệm" if so_c != 0 else "Vô số nghiệm"
            else:
                x = -so_c / so_b
                ketqua.value = f"x = {x}"
        else:           #pt bậc 2   ax^2+bx+c=0 (a!=0) => tính delta => tìm x
            delta = so_b**2 - 4*so_a*so_c      #delta= b^2-4ac
            if delta < 0:      #delta<0  ==> vô nghiệm
                ketqua.value = "PT vô nghiệm"
            elif delta == 0:         #delta=0 ==> -b/(2a)
                x = -so_b / (2 * so_a)
                ketqua.value = f"x = {x}"
            else:        #delta>0    ==>  x1=(-b+căn bậc 2 (delta)) / 2a
                         #                x2=(-b-căn bậc 2 (delta)) / 2a
                x1 = (-so_b + math.sqrt(delta)) / (2 * so_a) # sqrt: căn bậc 2
                x2 = (-so_b - math.sqrt(delta)) / (2 * so_a)
                ketqua.value = f"x1 = {x1}\nx2 = {x2}"
    except:
        ketqua.value = "Vui lòng chỉ nhập số!"
PushButton(app, command=tinhtoan, text="Tính toán")
app.display()