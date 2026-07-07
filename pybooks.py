stock = ['Modelo', 'Valor', 'Stock']

stock = {'8475HD': [387990,10], '2175HD': [327990,4], 'JjfFHD': [424990,1], 
              'fgdxFHD': [664990,21], '123FHD': [290890,32], '342FHD': [444990,7], 
              'GF75HD': [749990,2], 'UWU131HD': [349990,1], 'FS1230HD': [249990,0], 
                 }  

productos = {'8475HD': ['HP', 15.6, '8GB', 'DD', '1T', 'Intel Core i5', 'Nvidia GTX1050'], 
                      '2175HD': ['LENOVO', 14, '4GB', 'SSD', '512GB', 'Intel Core i5', 'Nvidia GTX1050'], 
                      'JjfFHD': ['ASUS', 14, '16GB', 'SSD', '256GB', 'Intel Core i7', 'Nvidia RTX2080Ti'], 
                     'fgdxFHD': ['HP', 15.6, '8GB', 'DD', '1T', 'Intel Core i3', 'integrada'], 
                     'GF75HD': ['ASUS', 15.6, '8GB', 'DD', '1T', 'Intel Core i7', 'Nvidia GTX1050'], 
                     '123FHD': ['LENOVO', 14, '6GB', 'DD', '1T', 'AMD Ryzen 5', 'integrada'], 
                     '342FHD': ['LENOVO', 15.6, '8GB', 'DD', '1T', 'AMD Ryzen 7', 'Nvidia GTX1050'], 
                     'UWU131HD': ['DELL', 15.6, '8GB', 'DD', '1T', 'AMD Ryzen 3', 'Nvidia GTX1050'], 
                           } 


def mostrarmenu():
    print("*"*3,"MENU PRINCIPAL","*"*3,"\n1. STOCK MARCA\n2. BÚSQUEDA POR PRECIO\n3. ACTUALIZAR PRECIO\n4. SALIR")
def stock_marca(marca, stock, productos):
    marca=input("Ingrese el nombre de la marca del producto:\n>").upper().strip()
    if marca in productos[0]:
        print (f"{[marca]}: {[stock]}")
def busqueda_precio(precio_min, precio_max, Valor):
    if precio_min==float or precio_max==float:
    
        return False
    else:
        for modelo in stock[{0}]:
            print("Proximamente")
def actualizar_precio(modelo, precio):
    modelo=input("Ingrese el modelo del producto a actualizar:\n>")
    precio=input("Ingrese el nuevo precio del producto:\n$")
    return precio in modelo in stock


while True:
    mostrarmenu()
    try:
        op=int(input("Ingrese una opcion:\n>"))
        if op==1:
            stock_marca
            print("Proximamente")
        elif op==2:
            precio_min=int(input("Ingrese el valor minimo del producto:\n>$"))
            precio_max=int(input("Ingrese el valor maximo del producto:\n>$"))
            busqueda_precio
            print("Proximamente")
        elif op==3:
            actualizar_precio
            print("Proximamente")
        elif op==4:
            print("Programa Finalizado.")
            break
        elif op>=5 or op<=0:
            print("Opcion invalida, reintentar")
    except:
        print("Procure solo colocar valores numericos y positivos de preferencia")
    
        