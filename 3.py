for Kiosk in range(1,4):
    Ma_nv = input('moi nhap ma nhan vien: ').strip()
    full_name = input('moi nhap ho va ten: ').strip()
    Departments = input('nhap phong ban cong tac: ')
    if Ma_nv == '' or full_name == '':
        print('[CANH BAO] du lieu ten hoac ma khong hop le ! huy bo tao ho so cho nhan vien nay')
    else:
        print('_____________________________________________________________________')
        print('ho so nhan vien')
        print('ma nhan vien:',Ma_nv)
        print('ho va ten:',full_name)
        print('phong ban cong tac:',Departments)
print('da hoan thanh chuong trinh')
        