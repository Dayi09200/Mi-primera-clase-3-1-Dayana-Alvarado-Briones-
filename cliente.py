from persona import Persona
from datetime import date
class Cliente(Persona):
    '''Clase que heredera de persona para crear un objeto de tipo cliente'''
    def __init__(self,id_cliente:int , fecha_registro:date ,cedula:str, nombre:str
                   , email:str, genero:str , ocupacion:str, edad:int,vip:bool):
        Persona.__init__(self, nombre=nombre, email=email, genero=genero
                         , edad=edad, ocupacion=ocupacion, cedula=cedula)
        self._id_cliente=id_cliente
        self._fecha_registro=fecha_registro
        self.vip=vip
    @property
    def id_cliente(self):
        return self._id_cliente

    @id_cliente.setter
    def id_cliente(self, nuevo_id_cliente):
        self._id_cliente = nuevo_id_cliente

    @property
    def fecha_registro(self):
        return self._fecha_registro

    @fecha_registro.setter
    def fecha_registro(self, nueva_fecha_registro):
        self._fechar_egistro = nueva_fecha_registro

    @property
    def vip(self):
        return self._vip

    @vip.setter
    def vip(self, nuevo_vip):
        self._vip = nuevo_vip

if __name__ == '__main__':
    objCliente1 = Cliente(nombre='Anthony Ruiz', email='anthoruiz@mail.com',
        genero='M', ocupacion='ingeniero',edad=20, cedula='0978986701',
        id_cliente=50,fecha_registro=date.today(),
        vip=True)

    print(objCliente1)
    print('*'.center(50, '*'))
    print(f'Nombre: {objCliente1.nombre}\n'
          f'Email: {objCliente1.email}\n'
          f'Id Cliente: {objCliente1.id_cliente}\n'
          f'Fecha de Registro: {objCliente1.fecha_registro}\n')

    objCliente2 = Cliente(
        nombre='María López',email='mlopez@mail.com',genero='F',
        ocupacion='doctora',edad=35,cedula='0923456789',id_cliente=51,
        fecha_registro=date.today(),vip=True)

    print(f'Nombre: {objCliente2.nombre}\n'
          f'Email: {objCliente2.email}\n'f'Id Cliente: {objCliente2.id_cliente}\n'
          f'VIP: {"TRUE" if objCliente2.vip else "FALSE"}\n')