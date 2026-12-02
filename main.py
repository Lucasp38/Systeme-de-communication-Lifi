from Formule_optique import Formule_optique
from bdd import reader_ods

# Dans un 1er temps on va calculé les puissances recues  avec differents modele de propagation
#Attention : les LED et les lasers doivent utiliser des modèles de propagation différents,
#et chaque photodiode doit utiliser sa responsivité à la longueur d'onde de l'émetteur.

from Formule_optique import Formule_optique, Modele_propagation_LED

DISTANCE = [0.01,0.02,0.03,0.04,0.05,0.06,0.07,0.08,0.09,0.1,0.2,0.3,0.4,0.5,0.6,0.7,0.8,0.9,1,2,3,5,10] # Distance en m

def main():

    emetteurs, recepteurs = reader_ods.initilisation_composants() # On récupère les données du fichier ODS.

    bpw34 = recepteurs[0]

    for d in DISTANCE:

        for emetteur in emetteurs:

            if emetteur.modele_propagation == 'laser_ellipitique' :

                rayon_parallele = Formule_optique.calculer_rayon_faisceau(divergence_deg=emetteur.divergence_parallele_deg,
                                                                      distance_m= d)
                rayon_perp = Formule_optique.calculer_rayon_faisceau(divergence_deg=emetteur.divergence_perpendiculaire_deg,
                                                                      distance_m= d)
                surface = Formule_optique.calculer_surface_faisceau_elliptique(rayon_parallele, rayon_perp)

                p_recue_w =Formule_optique.calculer_puissance_interceptee(surface_active_m2 = bpw34.surface_active_m2,
                                                                      surface_faisceau_m2 = surface,
                                                                      p_laser_w = emetteur.p_optique_w
                                                                      )

            elif emetteur.modele_propagation == 'led_angulaire' :

                p_recue_w = Modele_propagation_LED.puissance_recue_led(intensite_axiale_mw_sr= emetteur.intensite_axial_w_sr,
                                                                       surface_active_mm2=bpw34.surface_active_m2,
                                                                       distance_m= d,
                                                                       demi_angle_deg=emetteur.demi_angle_deg
                                                                       )

            i = Formule_optique.calculer_courant_photodiode(p_recue_w=p_recue_w,
                                                            responsivite_aw=bpw34.responsivite_aw)

            print(
                f"A {d} m : "
                f"{emetteur.nom} / {bpw34.nom} | "
                f"P = {p_recue_w * 1e9:.2f} nW | "
                f"I = {i * 1e9:.2f} nA"
            )










# Press the green button in the gutter to run the script.
if __name__ == '__main__':

    main()

