def tables(n):
    table=""
    for i in range(1,11):
        with open(f"Tables/Table_{n}.txt","w") as f:
            table+=(f"{n} x {i} = {n*i}\n")
            f.write(table)
for i in range(2, 21):
    tables(i)