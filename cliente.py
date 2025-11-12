from persona import Persona

class Cliente(Persona):
    '''Clase que heredera de persona para crear un objeto de tipo cliente'''
    def __init__(self,cod_cliente:str,direccion:str,cedula:str, nombre:str
                   , email:str, genero:str , ocupacion:str, edad:int):
        Persona.__init__(self, nombre=nombre, email=email, genero=genero
                         , edad=edad, ocupacion=ocupacion, cedula=cedula)
        self._cod_cliente=cod_cliente
        self._direccion=direccion
        self._tipo_cliente = 'Nuevo'  #Nuevo, Regular,VIP
    @property
    def cod_cliente(self):
        return self._cod_cliente

    @cod_cliente.setter
    def cod_cliente(self, nuevo_cod):
        self._cod_cliente = nuevo_cod

    @property
    def direccion(self):
        return self._direccion

    @direccion.setter
    def direccion(self, nueva_direccion):
        self._direccion = nueva_direccion

    @property
    def tipo_cliente(self):
        return self._tipo_cliente

    @tipo_cliente.setter
    def tipo_cliente(self, nuevo_tipo):
        if nuevo_tipo in ['Nuevo', 'Regular','VIP']:
            self._tipo_cliente = nuevo_tipo
        else:
            raise ValueError("Tipo de cliente debe ser: Nuevo, Regular o VIP")

if __name__ == '__main__':
    objCliente1 = Cliente(nombre='Anthony Ruiz', email='anthoruiz@mail.com',
                          genero='M', ocupacion='ingeniero', edad=20,
                          cedula='0978986701', cod_cliente='0050',
                          direccion='Rcto. Brisas del Daule')

    print(objCliente1)
    print('*'.center(50, '*'))
    print(f'Nombre: {objCliente1.nombre},\nEmail: {objCliente1.email},'
          f'\nDirección: {objCliente1.direccion},\nCódigo Cliente: {objCliente1.cod_cliente}'
          f'\nTipo Cliente: {objCliente1.tipo_cliente}')

    # Modificar tipo de cliente
    objCliente1.tipo_cliente = 'Regular'
    print(f'Tipo de cliente actualizado: {objCliente1.tipo_cliente}')

