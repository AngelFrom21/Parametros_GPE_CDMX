import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as tc

#funciones utilitarias para ETL:

def null_pinger(df):
  errs = []
  for columna in df.columns[6:]:
    for elemento in df[columna]:
      if type(elemento) is str and elemento not in errs and len(elemento)<4:
        try:
          float(elemento)
        except:
          errs.append(elemento)
      else:
        continue
  return errs

def filler(df: pd.DataFrame):
    for col in df.columns:
        if df[col].dtype != 'object':
            mean = round(np.mean(df[col]))
            df[col] = df[col].fillna(mean)
    return df

#correlacion modificada:
def correlator(df: pd.DataFrame, char: str, s: float):
    names = []
    cm = df.corr(numeric_only = True)
    lm = cm[char]
    pc = lm[lm>s]
    nc = lm[lm<-s]
    for indx in pc.index:
        names.append(indx)
    for indx in nc.index:
        names.append(indx)
    print(f'positive corrs:\n{pc}\nnegative corrs:\n{nc}\ncolumn names:\n{names}')

def coordFormatterLONG(x):
  if type(x) is str:
    x = x.replace('°','')
    x = x.replace('W', '')
    x = x.replace(' ','')
    x = x.replace('"','')
    x = x.replace("'","")
  else:
    pass
  return float(x)

def coordFormatterLAT(x):
  if type(x) is str:
    x = x.replace('°','')
    x = x.replace('N', '')
    x = x.replace(' ','')
    x = x.replace('"','')
    x = x.replace("'","")
  else:
    pass
  return float(x)

def rename_to_lower(df: pd.DataFrame):
    df = df.rename(str.lower, axis = 1)
    return df

def m_seeker(df: pd.DataFrame, str_list:list):
  matches = []
  for string in str_list:
    for col in df.columns:
      if string in col:
        matches.append(col)
  return matches

def singlePlot(df: pd.DataFrame):
  fig, ax = plt.subplots(1,2, figsize = (12,5))


  ax[0].scatter(df['pro_ocvp'],
                df['gradoesco'],
                s = 25)


  ax[0].set_title('pro_ocvp vs graproes año 2000')
  ax[0].set_xlabel('pro_ocvp')
  ax[0].set_ylabel('gradoesco')


  ax[1].scatter(df['longitud'],
                df['latitud'],
                alpha = 0.55,
                s = df['pro_ocvp']*12.5,
                c = df['gradoesco'],
                cmap = 'jet')
  ax[1].set_title('Distribución gradoesco 2000')
  ax[1].xaxis.set_major_formatter(tc.NullFormatter())
  ax[1].yaxis.set_major_formatter(tc.NullFormatter())

  fig.colorbar(ax[1].get_children()[0], ax = ax[1], label = 'Grado promedio')
  return plt.show()

def mplot(df1,df2):
  fig, axs = plt.subplots(2,3, figsize = (12,5))

  for i, var in enumerate(df1.columns[5:]):
      axs[0,i].scatter(df1[var],
                      df1['graproes'],
                      s = 25)
      axs[0,i].set_title(f'{var} 2010')
      axs[0,i].set_xlabel(var)
      axs[0,i].set_ylabel('graproes')

  for j, var in enumerate(df2.columns[5:]):
    axs[1,j].scatter(df2[var],
                    df2['graproes'],
                    s = 25)
    axs[1,j].set_title(f'{var} 2020')
    axs[1,j].set_xlabel(var)
    axs[1,j].set_ylabel('graproes')

  plt.tight_layout()

  return plt.show()

def heamapCompare(df1: pd.DataFrame, df2: pd.DataFrame):
  fig, axs = plt.subplots(2,3, figsize = (12,6), sharey=True, sharex=True)
  #movimiento sobre el año 2010:
  for i, var in enumerate(df1.columns[5:]):
    axs[0,i].scatter(df1['longitud'],
                    df1['latitud'],
                    s = df1[var]*4.5,
                     c = df1['graproes'],
                     cmap = 'jet',
                     alpha = 0.55)
    axs[0,i].set_title(f'{var} 2010')
    axs[0,i].set_ylim(190500,193000)
    axs[0,i].set_xlim(985000,993000)
    axs[0,i].xaxis.set_major_formatter(tc.NullFormatter())
    axs[0,i].yaxis.set_major_formatter(tc.NullFormatter())
    fig.colorbar(axs[0,i].get_children()[0], ax = axs[0,i], label = 'G.P.E')
  #movimineto en el 2020:
  for j, var in enumerate(df2.columns[5:]):
    axs[1,j].scatter(df2['longitud'],
                    df2['latitud'],
                    s = df2[var]*4.5,
                    c = df2['graproes'],
                    cmap = 'jet',
                    alpha = 0.55)
    axs[1,j].set_title(f'{var} 2020')
    axs[1,j].set_ylim(190500,193000)
    axs[1,j].set_xlim(985000,993000)
    fig.colorbar(axs[1,j].get_children()[0], ax = axs[1,j], label = 'G.P.E')

  plt.tight_layout()

  return plt.show()

#pre procesado:

df00 = pd.read_csv('cpv2000.csv', header = 0, skiprows = [x for x in range(1,8)], na_values=['*', 'N/D'])
df10 = pd.read_csv('cpv2010.csv', header = 0, skiprows = [x for x in range(1,8)], na_values=['*', 'N/D'])
df20 = pd.read_csv('cpv2020.csv', header = 0, skiprows = [x for x in range(1,8)], na_values=['*', 'N/D'])

#busqueda de valores nulos dentro de los dataframes:

#null_pinger(df00)
#null_pinger(df10)
#null_pinger(df20)

#renombrar las columnas de los dataframes, de mayusculas a minusculas

df00 = rename_to_lower(df00)
df10 = rename_to_lower(df10)
df20 = rename_to_lower(df20)

#cambio de formato para las coordenadas del año 2020, se llevan a formato de número

df20['longitud'] = df20['longitud'].apply(coordFormatterLONG)
df20['latitud'] = df20['latitud'].apply(coordFormatterLAT)


#imputación / sustitución con medidas centrales: media aritmetica

df00 = filler(df00)
df10 = filler(df10)
df20 = filler(df20)

#buscador de nombres de columnas segun un conjunto de caracteres

#m_seeker(df00, ['nom','long','latitud','gra'])
#m_seeker(df10, ['nom','long','latitud','gra'])
#m_seeker(df20, ['nom','long','latitud','gra'])

cols = ['nom_ent','nom_mun','longitud','latitud','graproes']
col00 = ['nom_ent','nom_mun','longitud','latitud','gradoesco']

#correlaciones de las variables medidas en cada senso con respecto a la variable dependiente: una a la vez
#correlator(df00, 'gradoesco', 0.2)
#correlator(df10, 'graproes', 0.2)
#correlator(df20, 'graproes', 0.2)


#ajuste de listas finales:

col0 = col00+['pro_ocvp']
col10 = cols+['tam_loc', 'prom_hnv', 'pro_ocup_c']
col20 = cols+['tamloc', 'prom_hnv', 'pro_ocup_c']

#segmentación de las columnas necesarias:

data00 = df00[col0]
data10 = df10[col10]
data20 = df20[col20]

#ajuste de nombre de columna
data20 = data20.rename(columns={'tamloc':'tam_loc'})

#localización en ciudad de mexico / distrito federal:

data00 = data00[data00['nom_ent']=='Distrito Federal']
data10 = data10[data10['nom_ent']=='Distrito Federal']
data20 = data20[data20['nom_ent']=='Ciudad de México']

#visualización

singlePlot(data00)


mplot(data10, data20)

heamapCompare(data10, data20)
