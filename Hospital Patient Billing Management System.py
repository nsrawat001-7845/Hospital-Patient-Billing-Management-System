def hospital_billing(*args):
    patient_result={}
    total_income=0
    total_discount=0
    final_income=0

    for patient_name,admission_days,room_charge,medicine_charge,doctor_charge in args:
        room_total=admission_days*room_charge
        total_bill=room_total+medicine_charge+doctor_charge
        if total_bill<5000:
            discount_rate=0
        elif total_bill<=10000:
            discount_rate=5
        elif total_bill<=20000:
            discount_rate=10
        else:
            discount_rate=15

        discount=total_bill*discount_rate/100
        final_bill=total_bill-discount
        total_income+=total_bill
        total_discount+=discount
        final_income+=final_bill

        patient_result[patient_name]={"days":admission_days,
                              "room_total":room_total,
                              "medicine":medicine_charge,
                              "doctor":doctor_charge,
                              "total_bill":total_bill,
                              "discount":discount,
                              "final_bill":final_bill}
    return patient_result,total_income,total_discount,final_income
patient_count=int(input("How many patient: "))
patient=[]
for i in range(patient_count):
    entered_name=input("Enter patient name:" )
    entered_days=int(input("Enter admission days: "))
    entered_room=int(input("Enter room charges: "))
    entered_medicine=int(input("Enter medicine charges: "))
    entered_doctor=int(input("Enter doctor charges: "))

    patient.append((entered_name,entered_days,entered_room,entered_medicine,entered_doctor))
billing_details,hospital_income,hospital_discount,hospital_final_income,=hospital_billing(*patient)
for display_name,details in billing_details.items():
    print("patient name: ",display_name)
    print("admission days: ",details["days"])
    print("room charge: ",details["room_total"])
    print("medicine charge: ",details["medicine"])
    print("doctor charges: ",details["doctor"])
    print("total bill: ",details["total_bill"])
    print("discount: ",details["discount"])
    print("final bill: ",details["final_bill"])
    print("------------------------------------------------------------------------------------------------")
print("hospital total income: ",hospital_income,)
print("hospital total discount: ",hospital_discount)
print("hospital final income: ",hospital_final_income)