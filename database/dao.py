from database.DB_connect import DBConnect
from model.filiale import Filiale

class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    # TODO


    def get_all_filiali(self):

        # Lista che conterrà gli oggetti filiali
        filiali = []

        connessione = DBConnect.get_connection()

        if connessione is None:
            return filiali

        cursor = None

        try:
            # Creiamo il cursor per eseguire le query SQL
            cursor = connessione.cursor()

            query = """
                        select id, codice, nome, citta, provincia, latitudine, longitudine 
                        from filiale
            """

            cursor.execute(query)
            risultati = cursor.fetchall()

            # Per ogni record creiamo un oggetto Filiale
            for row in risultati:

                filiale= Filiale(
                    row[0],
                    row[1],
                    row[2],
                    row[3],
                    row[4],
                    row[5],
                    row[6],
                )

                filiali.append(filiale)

        finally:
            # Chiudiamo il cursor dopo aver terminato le operazioni
            if cursor is not None:
                cursor.close()

            connessione.close()
        return filiali



    def get_edges(self, threshold):

        # Lista che conterrà gli oggetti edges
        edges = []

        connessione = DBConnect.get_connection()

        if connessione is None:
            return edges

        cursor = None

        try:
            # Creiamo il cursor per eseguire le query SQL
            cursor = connessione.cursor()

            query = """
                    SELECT
                        LEAST(id_filiale_origine, id_filiale_destinazione),
                        GREATEST(id_filiale_origine, id_filiale_destinazione),
                        AVG(importo)
                    FROM bonifico
                    GROUP BY
                        LEAST(id_filiale_origine, id_filiale_destinazione),
                        GREATEST(id_filiale_origine, id_filiale_destinazione)
                    HAVING AVG(importo) >= %s

            """

            cursor.execute(query, (threshold,))
            risultati = cursor.fetchall()

            #Per ogni record aggiungiamo alla lista la tupla restituita dalla query
            for row in risultati:
                edges.append(row)

        finally:
            # Chiudiamo il cursor dopo aver terminato le operazioni
            if cursor is not None:
                cursor.close()

            connessione.close()
        return edges


