import tkinter.ttk as ttk
from tkinter import *
import tkinter.messagebox as msgbox
import time
from glob import glob
#import keyboard

root = Tk()
root.title("LGETH AC C/BOX LQC Result Checking Program")
root.geometry('1024x768+0+0') #("1024x700+0+0")
root.resizable(False, False)
CBOX_SerialNo = ""   # Scan Barcode Text 값을 임의로 저장해 두기 위한 전역변수

# Subject 프레임
subject_frame = LabelFrame(root)
subject_frame.pack(fill="x", padx=5, pady=5)

lbl_name = Label(subject_frame, text="LGETH AC C/BOX LQC Result Checking Program v0.1", font=('Arial',24,'bold') )
lbl_name.pack(padx=5, pady=5)

# 검사 결과 확인 
def check_lqc():
    global CBOX_SerialNo    #전역변수를 땅겨 씀
    global txt_lqc_detail
    CBOX_SerialNo = txt_scan.get()
    txt_lqc_detail = ""

    txt_lqc1.delete(1.0, END)
    txt_lqc2.delete(1.0, END)
    txt_lqc3.delete(1.0, END)
    txt_lqc4.delete(1.0, END)
    txt_lqc5.delete(1.0, END)
    txt_lqc6.delete(1.0, END)
    txt_lqc7.delete(1.0, END)
    txt_lqc8.delete(1.0, END)

    txt_lqc1.insert(1.0, txt_lqc_detail) #"LQC2 검사내용 확인합니다."
    txt_lqc2.insert(1.0, txt_lqc_detail) #"LQC2 검사내용 확인합니다."
    txt_lqc3.insert(1.0, txt_lqc_detail) #"LQC3 검사내용 확인합니다."
    txt_lqc4.insert(1.0, txt_lqc_detail) #"LQC4 검사내용 확인합니다."
    txt_lqc5.insert(1.0, txt_lqc_detail) #"LQC5 검사내용 확인합니다."
    txt_lqc6.insert(1.0, txt_lqc_detail) #"LQC6 검사내용 확인합니다."
    txt_lqc7.insert(1.0, txt_lqc_detail) #"LQC7 검사내용 확인합니다."
    txt_lqc8.insert(1.0, txt_lqc_detail) #"LQC8 검사내용 확인합니다."

    #txt_scan (Barcode스캔 값을 전달받아 파일찾고, 검사결과 확인)
    #print("\n")
    #SerialNo = input("확인할 부품 일련번호(시스템 종료를 원할떄는'QUIT'을 입력하세요) :")
    #if SerialNo == "QUIT":
    #    break
    if len(str(CBOX_SerialNo)) == 21 :
        print("="*130)
        # 개별 PC의 LQC검사 결과 저장폴더에서 부품번호의 검사 결과 파일 찾아내기 : glob('d:\CBOX_LQC\LQC01\ABQ12345678THR0DQ0090*.txt')
        # LQC PC(8대) 공유폴더로를 네트워크 드라이브 등록해 준다(G: ~ N:) 
        LQC01= sorted(glob('g:\{CBOX_SerialNo}*.txt'.format(CBOX_SerialNo=CBOX_SerialNo))) 
        LQC02= sorted(glob('h:\{CBOX_SerialNo}*.txt'.format(CBOX_SerialNo=CBOX_SerialNo)))
        LQC03= sorted(glob('i:\{CBOX_SerialNo}*.txt'.format(CBOX_SerialNo=CBOX_SerialNo)))
        LQC04= sorted(glob('j:\{CBOX_SerialNo}*.txt'.format(CBOX_SerialNo=CBOX_SerialNo)))
        LQC05= sorted(glob('k:\{CBOX_SerialNo}*.txt'.format(CBOX_SerialNo=CBOX_SerialNo)))
        LQC06= sorted(glob('l:\{CBOX_SerialNo}*.txt'.format(CBOX_SerialNo=CBOX_SerialNo)))
        LQC07= sorted(glob('m:\{CBOX_SerialNo}*.txt'.format(CBOX_SerialNo=CBOX_SerialNo)))
        LQC08= sorted(glob('n:\{CBOX_SerialNo}*.txt'.format(CBOX_SerialNo=CBOX_SerialNo)))
    
#        LQC_Result = FindFile(1, LQC01)
#        print("호출함수에서 넘겨 받은 결과 = ", LQC_Result)
#        print("호출함수에서 넘겨 받은 결과 = ", FindFile(1, LQC01))
#        print("="*120)
        LQC01_Result = FindFile(1, LQC01)[0]  #호출함수를 실행하고, 돌려받은 리턴값에서 1번째[0] 값만 사용
        txt_lqc1.insert(1.0, txt_lqc_detail) #"LQC1~8 검사내용을 Global 변수로 받아서 표시합니다."
        txt_lqc_detail = ""
        LQC02_Result = FindFile(2, LQC02)[0]    
        txt_lqc2.insert(1.0, txt_lqc_detail) 
        txt_lqc_detail = ""
        LQC03_Result = FindFile(3, LQC03)[0]   
        txt_lqc3.insert(1.0, txt_lqc_detail) 
        txt_lqc_detail = ""
        LQC04_Result = FindFile(4, LQC04)[0]    
        txt_lqc4.insert(1.0, txt_lqc_detail) 
        txt_lqc_detail = ""
        LQC05_Result = FindFile(5, LQC05)[0] 
        txt_lqc5.insert(1.0, txt_lqc_detail)   
        txt_lqc_detail = ""        
        LQC06_Result = FindFile(6, LQC06)[0] 
        txt_lqc6.insert(1.0, txt_lqc_detail) 
        txt_lqc_detail = ""            
        LQC07_Result = FindFile(7, LQC07)[0] 
        txt_lqc7.insert(1.0, txt_lqc_detail)  
        txt_lqc_detail = ""         
        LQC08_Result = FindFile(8, LQC08)[0]
        txt_lqc8.insert(1.0, txt_lqc_detail) 
        txt_lqc_detail = ""        

        txt_scan.delete(0, END) #검사결과 확인이 끝났기때문에, 다음 스캔 입력을 위하여 txt_scan 입력 값을 삭제 한다

        if LQC01_Result == "OK" or LQC02_Result == "OK" or LQC03_Result == "OK" or LQC04_Result == "OK" or LQC05_Result == "OK" or LQC06_Result == "OK" or LQC07_Result == "OK" or LQC08_Result == "OK":
            print("====>최종 확인 결과 : PASS")
            print("-"*130)
            return "PASS"
        else:
            print("====>결과가 없거나 불합격(NG)입니다.")
            print("-"*130)
            return "NG"
 
    else:
        print("Null 값을 입력하였거나 부품번호의 글자수(21자리)를 벗어 납니다.정확한 정보를 입력하십시오.")
    #여기까지 로직프로그램을 합쳤습니다. (이거 맞게 하는 건지 모르겠네!!!)


#Barcode입력후에 Enter Key를 눌렀을때
def check_lqc_enter(event): 
    print("Enter 키를 입력하였습니다. : Barcode Scan = {}".format(txt_scan.get()))
    if len(txt_scan.get()) == 21:   # C/Box Barcode 21digits = "ABQ12345678THR0DQ0090"  
        curr_time = time.strftime("%Y%m%d_%H%M%S") # 2021년 8월 30일 11시 50분 50초  => 20210830_115050 
        txt_log.insert(1.0, "{0} : BAR Coce = {1} \ Enter Key was entered.\n".format(curr_time, txt_scan.get()))

        if check_lqc() == "PASS": # 메인 로직 소스 호출한다
            #lbl_barcode.insert(txt_scan.get())  # 메인 로직 소스를 조합하기전까지 Layout/Backgroud 칼라 확인을 위해서 추가한 문장입니다(삭제하세요) 
            #lbl_result.insert("PASS") # 메인 로직 소스를 조합하기전까지 Layout/Backgroud 칼라 확인을 위해서 추가한 문장입니다(삭제하세요)
            result_frame.configure(bg = "green")
            lbl_barcode.configure(text = CBOX_SerialNo, fg="black" ) #Barcode Scan text 표시
            lbl_result.configure(text="PASS", bg="green", fg="white")
            print("OKOKOKOKOKOOKOKOKOKOKOKOK")
        elif check_lqc() == "NG":
            result_frame.configure(bg = "red")
            lbl_barcode.configure(text = CBOX_SerialNo, fg="black" ) #Barcode Scan text 표시
            lbl_result.configure(text="NG",  bg="red", fg="white")
            print("NGNGNGNGNGNGNGNGGNNGNGNG")
        else:
            result_frame.configure(bg = "red")
            lbl_barcode.configure(text = CBOX_SerialNo, fg="black" ) #Barcode Scan text 표시
            lbl_result.configure(text="No Data",  bg="red", fg="black")
            print("No Data.................")

    else:   #추가 수정하세요.
        txt_scan.delete(0, END)
        print("Barcode Scan 정보 입력 오류 (21digits, Barcode 정보를 다시 확인하세요.)")
        result_frame.configure(bg = "white")
        lbl_barcode.configure(text = "Wrong Barcode", fg="red") #자리수(21) 만족하지 않을떄 Bracode scan text를 공백처리
        lbl_result.configure(text="",  bg="white", fg="white")


#Barcode입력후에 마우스로 버튼을 클릭했을때 
def check_lqc_button():  
    print("Button 버튼을 클릭하였습니다. : Barcode Scan = {}".format(txt_scan.get()))
    if len(txt_scan.get()) == 21:   # C/Box Barcode 21digits = "ABQ12345678THR0DQ0090"
        curr_time = time.strftime("%Y%m%d_%H%M%S") # 2021년 8월 30일 11시 50분 50초  => 20210830_115050 
        txt_log.insert(1.0, "{0} : BAR code = {1} / Mouse Button Clicked.\n".format(curr_time, txt_scan.get()))

        if check_lqc() == "PASS": # 메인 로직 소스 호출한다
            #lbl_barcode.insert(txt_scan.get())  # 메인 로직 소스를 조합하기전까지 Layout/Backgroud 칼라 확인을 위해서 추가한 문장입니다(삭제하세요) 
            #lbl_result.insert("PASS") # 메인 로직 소스를 조합하기전까지 Layout/Backgroud 칼라 확인을 위해서 추가한 문장입니다(삭제하세요)
            result_frame.configure(bg = "green")
            lbl_barcode.configure(text = CBOX_SerialNo, fg="black" ) #Barcode Scan text 표시
            lbl_result.configure(text="PASS", bg="green", fg="white")
            print("OKOKOKOKOKOOKOKOKOKOKOKOK")
        elif check_lqc() == "NG":
            result_frame.configure(bg = "red")
            lbl_barcode.configure(text = CBOX_SerialNo, fg="black" ) #Barcode Scan text 표시
            lbl_result.configure(text="NG",  bg="red", fg="white")
            print("NGNGNGNGNGNGNGNGGNNGNGNG")
        else:
            result_frame.configure(bg = "red")
            lbl_barcode.configure(text = CBOX_SerialNo, fg="black" ) #Barcode Scan text 표시
            lbl_result.configure(text="No Data",  bg="red", fg="black")
            print("No Data.................")

    else:  #추가수정하세여
        txt_scan.delete(0, END)
        print("Barcode Scan 정보 입력 오류 (21digits, Barcode 정보를 다시 확인하세요.)")
        result_frame.configure(bg = "white")
        lbl_barcode.configure(text = "Wrong Barcode", fg="red") #자리수(21) 만족하지 않을떄 Bracode scan text를 공백처리
        lbl_result.configure(text="",  bg="white", fg="white")


#LQC 검사 파일 찾기 ===LQC_TextLoading 프로그램에서 로직 합치기합니다===
def FindFile(Number, LQC_Filelists):
    LQC_Result=""
    LQC_No=str(Number)
    print("[[[ LQC#0"+LQC_No, " PC ]]]")
    i=0
    for x in LQC_Filelists:
        i=i+1
        print("Archived files ", i, " : ", x)
    print("LQC0"+LQC_No, " PC에 저장된 파일수 = ", i)
    #배열 주소는 0부터 시작함으로 -1
    if i>0:
        File_Name = LQC_Filelists[i-1]
        print("LQC0"+LQC_No, " PC에는 가장 최근 검사 파일 명 = ", File_Name)
        LQC_Result=str(CheckResult(File_Name))  # 검사 결과 확인요청
    else:
        File_Name = "없음"
        LQC_Result = "없음"
        print("LQC0"+LQC_No, " PC에는 찾는 파일이 없음")

    print("-"*50)    ### 구분
    print("CheckResult()호출함수에서 전달 받은 최종검사결과 : ", LQC_Result)
    print("-"*80)

    return LQC_Result, File_Name


#검사 결과(OK/NG) 확인  ===LQC_TextLoading 프로그램에서 로직 합치기합니다===
def CheckResult(File_Name):
    print("-"*50)    ### 구분
    print(" | FileFind 호출에서 넘겨 받은 결과 = ", File_Name)
    #LQC_File=open('d:\CBOX_LQC\LQC01\ABQ12345678THR0DQ0090_20201226123456.txt', 'r')

    LQC_File=open(File_Name, 'r')

    InspectionLine=LQC_File.readlines()
    j=0
    Text_find = "OK|OK"
    LQC_Result=""
    global txt_lqc_detail
    txt_lqc_detail =""

    print(' | 검사항목 라인수 : ', len(InspectionLine))
    print(' | 검사항목 부품번호/검사일시 : ', InspectionLine[1][4:52])
    #print(' | OK포함여부[0]: ', "OK|OK" in InspectionLine[0])    #해당 배열에 "OK|OK" 문자가 있는지 확인
    #print(' | OK문자 포함여부[0] : ', InspectionLine[1].endswith('OK|OK\n'))   #이 Method 약간 부정확, 그냥 한번 비교를 위해 쓰본다.(더 공부하자) 

    for i in range(len(InspectionLine)):  #검사항목 라인수
        #j = len(InspectionLine[i])  #각 검사항목 라인의 열수

        #print(" + ", i, "배열 위치["+str(j)+"] : ", InspectionLine[i][1:j-1])
        #print(" + ", i, "배열 위치["+str(j)+"] : ", InspectionLine[i][1:-1])5
        #print(" + " ,InspectionLine[i][0:5]+InspectionLine[i][52:-1]) # +  0001|Error Code-1|0|Val|0|Val|0|Val|0|Val||||NG|NG
        txtTrs = InspectionLine[i][52:-1]
        txtTrsNo = txtTrs.find("|")
        #print(txtTrs, txtTrsNo)
        txt_lqc_detail = txt_lqc_detail + str(InspectionLine[i][0:5]+txtTrs[0:txtTrsNo+1]+InspectionLine[i][-6:-1])+"\n"
        print(" + " ,InspectionLine[i][0:5]+txtTrs[0:txtTrsNo+1]+InspectionLine[i][-6:-1])  # +  0001|Error Code-1|OK|OK 
        if "OK|OK" in InspectionLine[i]:  #검사항목 라인수 마지막까지 "OK|OK"포함여부를 확인함.
            LQC_Result = "OK"
        
        else:
            LQC_Result = "NG"
            break
    
    print(" | Check Result함수 최종검사결과", LQC_Result)

    return LQC_Result

# Scan 입력 프레임
scan_frame = LabelFrame(root, text=" Scan 정보 입력 ")
scan_frame.pack(fill="x", padx=5, pady=5)

lbl_scan = Label(scan_frame, text=" BAR Code Scan ", font=('Arial',16, 'bold'))
lbl_scan.pack(side="left", padx=5, pady=5, ipady=5)

# Scan 입력 : <Enter> key  입력으로 ()함수 호출
txt_scan = Entry(scan_frame, text='', width=40, font=('Arial',24, 'bold'))
txt_scan.bind('<Return>', check_lqc_enter)
txt_scan.pack(side="left", fill="x", expand=True, padx=5, pady=5) # 입력창 높이 변경 : ipady=4

# Scan 입력 : "Inquiry" Button 클릭으로 ()함수 호출 
# #inquiry_scan.bind('<Button-1>', check_lqc) #btn_click)
inquiry_scan = Button(scan_frame, text=" Inqiury ", width=15, font=('Arial', 16, 'bold'), command=check_lqc_button)
inquiry_scan.pack(side="right", padx=5, pady=5, ipady=5)

# 검사 히스토리 프레임
history_frame = LabelFrame(root, text=" LQC Inspection History ")
history_frame.pack(fill="x", padx=5, pady=5, ipady=5)

# 그리드 첫째줄(0) : LQC1/LQC2/LQC3/LQC4
txt_lqc1 = Text(history_frame, width=35, height=15)#, text="LQC1", width=33, height=15)
txt_lqc2 = Text(history_frame, width=35, height=15)#, text="LQC2", width=33, height=15)
txt_lqc3 = Text(history_frame, width=35, height=15)#, text="LQC3", width=33, height=15)
txt_lqc4 = Text(history_frame, width=35, height=15)#, text="LQC4", width=33, height=15)

txt_lqc1.grid(row=0, column=0)#, sticky=N+E+W+S, padx=10, pady=5) #sticky=동/서/남/북 방향으로 그리드가 채워짐
txt_lqc2.grid(row=0, column=1)#, sticky=N+E+W+S, padx=3, pady=3)
txt_lqc3.grid(row=0, column=2)#, sticky=N+E+W+S, padx=3, pady=3)
txt_lqc4.grid(row=0, column=3)#, sticky=N+E+W+S, padx=3, pady=3)

# 그리드 첫째줄(1) : LQC5/LQC6/LQC7/LQC8
txt_lqc5 = Text(history_frame, width=35, height=15)#, text="LQC5", width=33, height=15)
txt_lqc6 = Text(history_frame, width=35, height=15)#, text="LQC6", width=33, height=15)
txt_lqc7 = Text(history_frame, width=35, height=15)#, text="LQC7", width=33, height=15)
txt_lqc8 = Text(history_frame, width=35, height=15)#, text="LQC8", width=33, height=15)

txt_lqc5.grid(row=1, column=0)#, sticky=N+E+W+S, padx=10, pady=3) #sticky=동/서/남/북 방향으로 그리드가 채워짐
txt_lqc6.grid(row=1, column=1)#, sticky=N+E+W+S, padx=3, pady=3)
txt_lqc7.grid(row=1, column=2)#, sticky=N+E+W+S, padx=3, pady=3)
txt_lqc8.grid(row=1, column=3)#, sticky=N+E+W+S, padx=3, pady=3)

# Daily Checking Log 출력 프레임(Left)
curr_date = time.strftime("%Y/%m/%d")
log_frame = LabelFrame(root, height=3, text=" Daily checking Log [{}] ".format(curr_date), font=('Arial',12,'bold'))
log_frame.pack(side='left', padx=5, pady=5, ipady=5)

txt_log = Text(log_frame)
txt_log.pack(fill="x", padx=5, pady=5, ipady=5)
txt_log.insert(1.0, "Please scan for barcode of the control box............\n")

# Result 출력(Rigth)
result_frame = LabelFrame(root, height=3, text=" LQC Checking Result ", font=('Arial',12,'bold'))
result_frame.pack(side='right', padx=5, pady=5, ipady=5)

lbl_barcode = Label(result_frame, text="123456789012345678901", font=('Arial',24,'bold'), width=23) 
lbl_barcode.pack(fill="x", padx=5, pady=5, ipady=5)

lbl_result = Label(result_frame, text="WAIT", font=('Arial',60,'bold')) 
lbl_result.pack(fill="x", padx=5, pady=5, ipady=5)


# 종료버튼 추가하고, Log 저장기능 처리해야 하나? 모르겠네.... 일단 해보고!

txt_scan.focus()
root.mainloop()


