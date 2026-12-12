"""InBoundInterpreteVoz: clase del diagrama «INV - Inventario y Almacén». Generado por herramientas/generar_esqueleto.py."""
from __future__ import annotations


class InBoundInterpreteVoz:
    """
    Módulo: Gestión de Inventario y Almacén (INV)
    Subpaquete: Vista
    Estereotipo: «boundary»
    """

    def __init__(self) -> None:
        self.comandoVozRecibido = None
        self.terminoPiezaExtraido = None

    def recibirComandoVoz(self, comando, sesion):
        """Entrada del Intérprete de Voz (POST /alexa): `comando` es el texto del slot (decisión 17).

        Extrae el término de la pieza y lo entrega a ControladorLocalizarArticulo.procesarComandoVoz;
        devuelve lo que arma OutBoundInterpreteVoz.enviarConfirmacionVoz (mensaje hablado).
        """
        from geartrace.inv import ensamblado

        self.comandoVozRecibido = comando
        self.terminoPiezaExtraido = (comando or "").strip()
        controlador = ensamblado.crear_controlador_localizar_articulo()
        return controlador.procesarComandoVoz(self.terminoPiezaExtraido, sesion)
