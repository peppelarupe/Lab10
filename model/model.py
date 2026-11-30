from database.dao import DAO
import networkx as nx

class Model:
    def __init__(self):
        self._nodes = None
        self._edges = None
        self.G = nx.Graph()

    def costruisci_grafo(self, threshold):
        """
        Costruisce il grafo (self.G) inserendo tutte le Filiali (i nodi) presenti e filtrando i Collegamenti con
        importo medio per bonifico >= threshold (euro)
        """
        # TODO

        dao = DAO()

        # Recuperiamo tutte le filiali e le inseriamo come nodi
        self._nodes = dao.get_all_filiali()


        self.G = nx.Graph()
        self.G.add_nodes_from(self._nodes)

        # Recuperiamo i collegamenti filtrati
        self._edges = dao.get_edges(threshold)

        # Creiamo un dizionario per associare ID e oggetti Filiale
        filiali_dict = {}

        for filiale in self._nodes:
            filiali_dict[filiale.id] = filiale

        # Inseriamo gli archi pesati
        for row in self._edges:
            id1 = row[0]
            id2 = row[1]
            peso = row[2]

            self.G.add_edge(
                filiali_dict[id1],
                filiali_dict[id2],
                weight=peso
            )

    def get_num_edges(self):
        """
        Restituisce il numero di Collegamenti (edges) del grafo
        :return: numero di edges del grafo
        """
        # TODO

        return self.G.number_of_edges()

    def get_num_nodes(self):
        """
        Restituisce il numero di Filiali (nodi) del grafo
        :return: numero di nodi del grafo
        """
        # TODO

        return self.G.number_of_nodes()

    def get_all_edges(self):
        """
        Restituisce tutti i Collegamenti (gli edges) con i corrispondenti pesi
        :return: gli edges del grafo con gli attributi (il weight)
        """
        # TODO
        return self.G.edges(data=True)  # quel data=true significa che vogliamo recuperare anche gli attributi degli archi, quindi nel nostro caso il peso weight

