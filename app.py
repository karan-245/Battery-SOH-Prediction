from flask import Flask,render_template,request
import joblib,sqlite3,matplotlib.pyplot as plt,pandas as pd,numpy as np

app=Flask(__name__)
model=joblib.load("model/model.pkl")

conn=sqlite3.connect("history.db",check_same_thread=False)
c=conn.cursor()
c.execute("CREATE TABLE IF NOT EXISTS hist(cycle REAL,soh REAL)")

@app.route("/",methods=["GET","POST"])
def home():
    pred=None
    if request.method=="POST":
        cycle=float(request.form["cycle"])
        v=float(request.form["voltage"])
        i=float(request.form["current"])
        t=float(request.form["temp"])
        pred=round(model.predict([[cycle,v,i,t]])[0],2)
        c.execute("INSERT INTO hist VALUES(?,?)",(cycle,pred))
        conn.commit()

    data=c.execute("SELECT * FROM hist").fetchall()

    # graph
    if data:
        df=pd.DataFrame(data,columns=["cycle","soh"])
        plt.figure()
        plt.plot(df["cycle"],df["soh"])
        plt.xlabel("Cycle"); plt.ylabel("SOH")
        plt.savefig("static/graph.png")
        plt.close()

    return render_template("index.html",pred=pred,data=data)

app.run(debug=True)
