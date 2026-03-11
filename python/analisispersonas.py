import pandas as pd


def carga_datos(ruta):
    df = pd.read_csv(ruta)
    return df


def explorar(df):
    print("Primeras filas")
    print(df.head())
    print("\nInformación del DataFrame")
    df.info()
    print("\nEstadística descriptiva")
    print(df.describe())


def salarioxgenero(df):
    promedio = df.groupby("gender")["salary"].mean()
    return promedio


def generomasalario(prom):
    return prom.idxmax(), prom.max()


def main():
    df = carga_datos("data.csv")
    explorar(df)

    prome = salarioxgenero(df)
    genero, salario = generomasalario(prome)

    print("\nSalario promedio por género")
    print(prome.round(0).astype(int))
    print(f"\nGénero con mayor salario: {genero} con ${salario:.2f}")


