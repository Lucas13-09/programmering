print("glass 20, läsk 20, varmkorv 15, godis 10")
print("vad vill du ha") 

thing = input()
cost =0
if thing =="glass":
    print("hur mångar glassar vill du ha")
    cost=20

elif thing == "varmkorv":
    print("hur mångar varmkorvar vill du ha")
    cost=15

elif thing == "godis":
    print("hur mångar godisar vill du ha")
    cost=10

elif thing == "läsk":
    print("hur mångar läskar vill du ha")
    cost=20

amount =input()
amount = int(amount)
total_cost=amount*cost

print("ok då blir det" , total_cost,"ha inte en trevig dag")
