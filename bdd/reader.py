import pandas as pd
from pandas import ExcelFile
from Composants import Emetteur, Recepteur
from typing import cast

from pathlib import Path

DATA_FOLDER = Path("C:/Users/Lucas Pinon/Desktop/Lucas/Projet_LIFI/POC/Optical_Communication_Lifi_POC/BDD")
FILE_TO_OPEN = DATA_FOLDER / "Liste_composants.ods"
LIST_COMPONENT = "Liste_composants.ods"

def load_file(path : str) -> ExcelFile :

    try :

        file = pd.ExcelFile(path_or_buffer=path, engine="odf")  # Ouvre le fichier comme un objet
        return file

    except FileNotFoundError as e:

        raise FileNotFoundError(

            f"Impossible de trouver le fichier : {path}"

        ) from e

def close_file(file: pd.ExcelFile) -> None:

    if file is not None:
        file.close()

def get_sheets(file: pd.ExcelFile) -> tuple[pd.DataFrame, pd.DataFrame]:

    sheet_emetteur = cast(
        pd.DataFrame,
        file.parse(sheet_name="Emetteur", header=1)
    )

    sheet_recepteur = cast(
        pd.DataFrame,
        file.parse(sheet_name="Recepteur", header=1)
    )

    return sheet_emetteur, sheet_recepteur

def get_data_sheet(sheet: pd.DataFrame) -> list[dict]:

    active_rows = sheet.dropna(how="all")

    list_data = []

    for _, row_data in active_rows.iterrows():
        list_data.append(row_data.to_dict())

    return list_data
"""
def create_emetteur(sheet: tuple[pd.DataFrame,pd.DataFrame]) -> list[Emetteur]:

    sheet_emetteur = sheet[0]
    list_emetteur = []

    # Appel de la fonction spécialisée
    list_data = get_data_sheet(sheet_emetteur)

    for ligne_actuelle in list_data:

        new_emetteur = Emetteur(
            nom=ligne_actuelle["Reference"],
            p_optique_mw=ligne_actuelle["P_optique_w"],
            divergence_parallele_deg=ligne_actuelle["divergence_parallele_deg"],
            divergence_perpendiculaire_deg=ligne_actuelle["divergence_perpendicualire_deg"],
            longueur_onde_nm=ligne_actuelle["Lambda"],
            i_th_ma=ligne_actuelle["Ith"],
            i_op_ma=ligne_actuelle["iop"],
            v_op_v=ligne_actuelle["vop"],
            rise_time_ns=ligne_actuelle["RT"],
            fall_time_ns=ligne_actuelle["FT"],
        )

        list_emetteur.append(new_emetteur)

    return list_emetteur

def create_recepteur(sheet: tuple[pd.DataFrame,pd.DataFrame]) -> list[Recepteur]:

    sheet_recepteur = sheet[1]
    list_recepteur= []

    # Appel de la fonction spécialisée
    list_data = get_data_sheet(sheet_recepteur)

    for ligne_actuelle in list_data:

        new_recepteur = Recepteur(
            nom = ligne_actuelle.get("Reference"),
            surface_active_mm2=ligne_actuelle.get("surface_active_mm2"),
            responsivite_aw = ligne_actuelle.get("Responsivite_aw"),
            lambda_min_nm = ligne_actuelle.get("lambda_min_nm"),
            lambda_max_nm = ligne_actuelle.get("lambda_max_nm"),
            lambda_mesure_nm = ligne_actuelle.get("lambda_mesure_nm"),
            capacite_junction_pf = ligne_actuelle.get("capacité_pf"),
            i_dark_na = ligne_actuelle.get("i_dark_na"),
            vr_mesure_v = ligne_actuelle.get("vr_mesure_v"),
            rise_time_ns = ligne_actuelle.get("rise_time_ns"),
            fall_time_ns = ligne_actuelle.get("fall_time_ns"),
            frequence_coupure_hz = ligne_actuelle.get("fc_mhz")
        )

        list_recepteur.append(new_recepteur)

    return list_recepteur

def initilisation_composants() -> tuple[list[Emetteur], list[Recepteur]]:

    fichier_bdd = load_file(FILE_TO_OPEN)
    Onglets = get_sheets(fichier_bdd)

    Liste_emetteurs = create_emetteur(Onglets)
    Liste_recepteurs = create_recepteur(Onglets)

    close_file(fichier_bdd)

    return Liste_emetteurs, Liste_recepteurs
"""
if __name__ == "__main__":
    list_composant = load_file(LIST_COMPONENT)
    onglets_emetteur= get_sheets(list_composant)
"""
    emtteurs = create_emetteur(onglets_emetteur)
    recepteurs = create_recepteur(onglets_emetteur)

    print(emtteurs)
    print(recepteurs)

    a,b=initilisation_composants()

    print(a)
    print(b)

"""