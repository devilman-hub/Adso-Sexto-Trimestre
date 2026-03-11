import pandas as pd
import matplotlib.pyplot as plt
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,Table,Image
from reportlab.lib.styles import  getSampleStyleSheet, ParagraphStyle
from reportlab.lib  import colors


def carga_datos(ruta):
    df = pd.read_csv(ruta)
    return df

   
def explorar(df):
    print("Primera filas")
    print(df.head())
    print("\n Informacion  del DataFrame")
    print(df.info())
    print("\n Estadistica descriptiva")
    print(df.describe())
    

def salariopxgenero(df):
    Promedio = df.groupby("gender")["salary"].mean()

    return Promedio 

def generomasalario(prom):
    return prom.idxmax(),prom.max()

def promedios(df):
    Pedades = df["age"].mean()
    Promedios = df["salary"].mean()
    Media = df["salary"].median()
    Dis = df["salary"].std()

    return Pedades,Promedios,Media,Dis
def rangosedad(df):
    bins = [18,30,40,50,60,100]
    labels = ["18-30","31-40","41-50","51-60","60+"]
    df["rango_edad"] = pd.cut(df["age"],bins=bins,labels=labels)
    Promedioed = df.groupby("rango_edad")["salary"].mean()

    return Promedioed
def probalidadsalario(df,valor):
    probalid= (df["salary"] > valor).mean() * 100

    return probalid
def generar_pdf(dataf,nompdf):
    #crear documento 
    docu = SimpleDocTemplate(nompdf)
    styles = getSampleStyleSheet()
    elemen = []

   

    Spersonalizado = ParagraphStyle('miestilo',
                                    parent = styles['Normal'],
                                    fontName='Helvetica-Bold',
                                    fontSize =14,
                                    textColor=colors.blue,
                                    spaceAfter=10)
    elemen.append(Paragraph("REPORTE DE ANALISIS DE SALARIO",Spersonalizado))
    elemen.append(Spacer(1,20))
    elemen.append(Image("Grafico_genero.png",width=400,height=250))
    elemen.append(Spacer(1,20))
    elemen.append(Image("grafico_rangoedad.png",width=400,height=250))
    elemen.append(Spacer(1,20))
    elemen.append(Image("distribuccion.png",width=400,height=250))
    
    data = [dataf.columns.tolist()] + dataf.values.tolist()
    tabla = Table(data)

    elemen.append(tabla)
    docu.build(elemen)

    print(f"PDF '{nompdf}' Documento generado")

def grafico_salarioge(promedio):
    plt.figure()
    #crear una lista de colores  de acuerdo al genero
    colores = []
    for genero  in promedio.index:
        if genero == "Female":
            colores.append("pink")
        elif genero == "Male":
            colores.append("blue")
        else:
            colores.append("gray")        
    promedio.plot(kind="bar",color=colores)
    plt.title("Salario Promedio por genero")
    plt.xlabel("Genero")
    plt.ylabel("Salario Promedio")
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.savefig("Grafico_genero.png")
    plt.close()

def grafrangosal(rangos):
    plt.figure()
    colores = ["green","orange","purple","red","blue"]
    rangos.plot(kind="barh",color=colores)
    plt.title("Salario promedio por rango de edad")
    plt.xlabel("Salario Promedio")
    plt.ylabel("Rango de edad")
    plt.tight_layout()
    plt.savefig("grafico_rangoedad.png")
    plt.close()    

def graficodistri(df):
    plt.figure()
    plt.hist(df["salary"], bins=10,color="orange",edgecolor="black",linewidth=1.0)
    plt.title("Distribucción de salarios")
    plt.xlabel("Salario")
    plt.ylabel("Frecuencia")
    plt.tight_layout()
    plt.savefig("distribuccion.png")
    plt.close()

def dashboard_p(df):
    #crear los rangos de edad
    bins = [18,30,40,50,60,100]
    labels= ["18-30","31-40","41-50","51-60","60+"]
    df["rango_edad"] = pd.cut(df["age"],bins=bins,labels=labels)
    #crear la figura


    fig,axes = plt.subplots(2,2, figsize=(15,10))
    fig.patch.set_facecolor("#649ebb")

    #Promedio x genero
    prome = df.groupby("gender")["salary"].mean()

    colores = []
    for genero in prome.index:
        if genero == "Female":
            colores.append("pink")
        elif genero == "Male":
            colores.append("blue")
        else:
            colores.append("gray")

    axes[0,0].bar(prome.index, prome.values, color=colores)
    axes[0,0].set_title("Salario promedio por genero",fontsize=12, fontweight="bold")
    axes[0,0].set_xlabel("Genero")
    axes[0,0].set_ylabel("Salario")

    

    #histograma

    axes[0,1].hist(df["salary"],bins=10, color="orange", edgecolor="black")
    axes[0,1].set_title("Distribuccion de salarios",fontsize=12, fontweight="bold")
    axes[0,1].set_xlabel("salario")
    axes[0,1].set_ylabel("frecuencia")

    #salarios por genero

    salariofe = df[df["gender"]=="Female"]["salary"]
    salarioma = df[df["gender"]=="Male"]["salary"]

    axes[1,0].boxplot([salariofe,salarioma],
    labels=["Female","Male"],
    patch_artist=True)
    axes[1,0].set_title("Salario x genero",fontsize=12, fontweight="bold")
    axes[1,0].set_ylabel("Salario")
       
    #salario x rango de edad

    rango = df.groupby("rango_edad")["salary"].mean()

    axes[1,1].barh(rango.index.astype(str), rango.values, color="purple")
    axes[1,1].set_title("Salario por rango de edad",fontsize=12, fontweight="bold")
    axes[0,1].set_xlabel("salario")


    plt.suptitle("Dashoard analisis de salarios",fontsize=16)
    plt.tight_layout()
    plt.show()

def main():
    df =carga_datos("data.csv")
    print(df)
    explorar(df)
    dashboard_p(df)
    Prome = salariopxgenero(df)

    grafico_salarioge(Prome)
    genero,salario =  generomasalario(Prome)
    Pedades,Promedios,Media,Dis =  promedios(df)

    dt = rangosedad(df)
    grafrangosal(dt)
    graficodistri(df)
    print("Salario promedio por genero")
    print(Prome.round(0).astype(int))
    print(f"Genero con mayor salario {genero} (${salario:.2f})")
    print(f"Edad Promedio : {Pedades}")
    print("Salario Promedio ",round(Promedios,2))
    print("Media del salario " , round(Media,2))
    print("Desviacion Salario " , round(Dis,2))
    print("Salario promedio por rango de edad:" ,dt.round(2))
    print(f"Probabilidad salario > 8000 :{probalidadsalario(df,8000):.2f}")

    analisis = pd.DataFrame({
        "Indicador":[
            "Salario Promedio Female",
            "Salario promedio Male",
            "Genero con mayor Salario",
            "Edad promedio",
            "Salario promedio",
            "Media salario",
            "Desviacion Salario",
            "Salario promedio por rango de edad",
            "Probalidad Salario > 8000",
            



        ],
        "Valor":[
            Prome.get("Female",0),
            Prome.get("Male",0),
            genero,
            round(Pedades,2),
            round(Promedios,2),
            round(Media,2),
            round(Dis,2),
            round(dt,2),
            probalidadsalario(df,8000)

        ]
    })
    analisis.to_csv("analisis_salarios.csv" , index=False)
    print("Reporte creado")
    generar_pdf(analisis,"Analisis de salarios.pdf")
    
    
main()    