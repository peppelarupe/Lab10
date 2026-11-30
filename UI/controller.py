import flet as ft
from UI.view import View
from model.model import Model


class Controller:
    def __init__(self, view: View, model: Model):
        self._view = view
        self._model = model

    def mostra_collegamenti(self, e):
        """
        Funzione che controlla prima se il valore dell'importo inserito sia valido (es. non deve essere una stringa) e
        poi popola "self._view.lista_visualizzazione" con le seguenti info
        * Numero di Filiali presenti
        * Numero di Collegamenti
        * Lista di Collegamenti che superano l'importo indicato come soglia
        """
        # TODO

        importo = self._view.importo_medio_minimo.value

        if importo == "" or importo is None:
            self._view.show_alert("Inserire un importo medio minimo!")
            return

        #controlliamo che l'importo sia un numero
        try:
            threshold = float(importo)
        except ValueError:
            self._view.show_alert("Inserire un valore numerico!")
            return


        #costruiamo il grafo usando la soglia
        self._model.costruisci_grafo(threshold)

        num_filiali=self._model.get_num_nodes()
        num_collegamenti=self._model.get_num_edges()
        archi=self._model.get_all_edges()


        #svuotiamo la lista di visualizzazione
        self._view.lista_visualizzazione.controls.clear()

        # Visualizziamo il numero di filiali e il numero di collegamenti
        self._view.lista_visualizzazione.controls.append(ft.Text(f"Numero di Filiali: {num_filiali}"))

        self._view.lista_visualizzazione.controls.append(ft.Text(f"Numero di Collegamenti: {num_collegamenti}"))

        # Visualizziamo tutti i collegamenti con i rispettivi pesi
        for arco in archi:
            filiale1 = arco[0]
            filiale2 = arco[1]
            peso = arco[2]['weight']

            self._view.lista_visualizzazione.controls.append(ft.Text(f"{filiale1} - {filiale2}: {peso:.2f} €"))

        # Aggiorniamo la View
        self._view.update()

