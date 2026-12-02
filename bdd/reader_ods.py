import pandas as pd
from pandas import ExcelFile
from Composants import Emetteur, Recepteur

from pathlib import Path

DATA_FOLDER = Path("C:/Users/Lucas Pinon/Desktop/machine/bdd")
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

def get_sheets(file: pd.ExcelFile) -> tuple[pd.DataFrame,pd.DataFrame,pd.DataFrame]:

    sheet_emetteur = pd.read_excel(
        file,
        sheet_name="Emetteur",
        header=1)

    sheet_recepteur = pd.read_excel(
        file,
        sheet_name="Recepteur",
        header=1)

    sheet_responsivite = pd.read_excel(
        file,
        sheet_name="Responsivite",
        header=0
    )

    return sheet_emetteur, sheet_recepteur, sheet_responsivite

def get_data_sheet(sheet: pd.DataFrame) -> list[dict]:

    active_rows = sheet.dropna(how="all").fillna(0)

    list_data = []

    for _, row_data in active_rows.iterrows():
        list_data.append(row_data.to_dict())

    return list_data

def create_emetteur(sheet: tuple[pd.DataFrame,pd.DataFrame,pd.DataFrame]) -> list[Emetteur]:

    sheet_emetteur = sheet[0]
    list_emetteur = []

    # Appel de la fonction spécialisée
    list_data = get_data_sheet(sheet_emetteur)

    for ligne_actuelle in list_data:

        new_emetteur = Emetteur(
            nom=ligne_actuelle["Reference"],
            composant=ligne_actuelle["Type"],
            p_optique_mw=ligne_actuelle["P_opt_mW"],
            p_optique_max_mw=ligne_actuelle["P_opt_max_mW"],
            modele_propagation=ligne_actuelle["model_propagation"],
            divergence_parallele_deg=ligne_actuelle["div_parallele_deg"],
            divergence_perpendiculaire_deg=ligne_actuelle["div_perpendiculaire_deg"],
            longueur_onde_nm=ligne_actuelle["Lambda_nm"],
            i_th_ma=ligne_actuelle["Ith_mA"],
            i_op_ma=ligne_actuelle["Iop_mA"],
            v_op_v=ligne_actuelle["Vop_V"],
            rise_time_ns=ligne_actuelle["Rise_time_ns"],
            fall_time_ns=ligne_actuelle["Fall_time_ns"],
            intensite_axial_mw_sr=ligne_actuelle["intensite_axial_mw_sr"],
            demi_angle_deg=ligne_actuelle["demi_angle_deg"],
            v_op_max_v=ligne_actuelle["Vop_max_V"],
            i_op_max_ma=ligne_actuelle["Iop_max_mA"])


        list_emetteur.append(new_emetteur)

    return list_emetteur

def create_recepteur(sheet: tuple[pd.DataFrame,pd.DataFrame,pd.DataFrame]) -> list[Recepteur]:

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
            capacite_junction_pf = ligne_actuelle.get("capacite_pf"),
            i_dark_na = ligne_actuelle.get("i_dark_na"),
            vr_mesure_v = ligne_actuelle.get("vr_mesure_v"),
            rise_time_ns = ligne_actuelle.get("rise_time_ns"),
            fall_time_ns = ligne_actuelle.get("fall_time_ns"),
            frequence_coupure_mhz=ligne_actuelle.get("fc_mhz")
        )

        list_recepteur.append(new_recepteur)

    return list_recepteur

def get_responsivite(sheet:tuple[pd.DataFrame,pd.DataFrame,pd.DataFrame]):

    sheet_responsivite = sheet[2]

    print(sheet_responsivite)

def initilisation_composants() -> tuple[list[Emetteur], list[Recepteur]]:

    fichier_bdd = load_file(FILE_TO_OPEN)
    onglets = get_sheets(fichier_bdd)

    liste_emetteurs = create_emetteur(onglets)
    liste_recepteurs = create_recepteur(onglets)

    close_file(fichier_bdd)

    return liste_emetteurs, liste_recepteurs





if __name__ == "__main__":

    file = load_file(FILE_TO_OPEN)
    sheet= get_sheets(file)
    ra = get_responsivite(sheet)


    """
    a,b=initilisation_composants()

    print(a[0])
    print(b)

    """