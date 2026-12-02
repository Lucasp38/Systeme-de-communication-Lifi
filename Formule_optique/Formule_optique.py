import math

#### Tool Kit équation physique optique ####

def calculer_rayon_faisceau(divergence_deg : float, distance_m:float) -> float:
    """
    R = d * tan (theta/2)
    avec theta l'angle plein de divergence
    d la distanc en m
    R le rayon du faisceau en m
    """
    theta_rad = math.radians(divergence_deg)  # Convertion deg en radian : deg * (pi/180)
    rayon_m = distance_m * math.tan(theta_rad / 2)  # formule rayon du faisceau

    return rayon_m

def calculer_surface_faisceau_circulaire(rayon_m: float) -> float:
    """
    S_faisceau = pi * R²
    avec R le rayon du faisceau en m
    S_faisceau la surface en m²
    """
    surface_faisceau_m2 = math.pi * rayon_m**2

    return surface_faisceau_m2

def calculer_surface_faisceau_elliptique(rayon_par_m: float,rayon_perp_m: float) -> float:
        """
        S_faisceau = pi * R_par * R_perp

        R_par : demi-axe parallèle du faisceau en m
        R_perp : demi-axe perpendiculaire du faisceau en m
        S_faisceau : surface elliptique en m²
        """

        surface_faisceau_m2 = math.pi * rayon_par_m * rayon_perp_m

        return surface_faisceau_m2

def calculer_puissance_interceptee(surface_active_m2: float,surface_faisceau_m2: float,p_laser_w: float) -> float:
    """
    Calcule la puissance optique interceptée.

    Entrées :
    - surface_active_m2 : m²
    - surface_faisceau_m2 : m²
    - p_laser_w : W

    Retour :
    - Puissance reçue en W.
    """

    if surface_faisceau_m2 <= 0:
        raise ValueError("Surface du faisceau invalide.")

    if surface_active_m2 < 0 or p_laser_w < 0:
        raise ValueError("Surface ou puissance négative.")

    fraction = min(
        1.0,
        surface_active_m2 / surface_faisceau_m2
    )

    return p_laser_w * fraction

def calculer_courant_photodiode(p_recue_w :float,
                                responsivite_aw:float) -> float:
    """
    I_photo= P_reçue * R
    avec P_reçue  en W
    R responsivité en A/W
    """
    i_recue_a = p_recue_w * responsivite_aw

    return i_recue_a

def calculer_bande_passante():
    """
    Fc = 0.35 * max(Trise,Tfall)
    Fc_systeme = 1/(sqrt((1/Fc_laser²)+(1/Fc_laser²)))
    """


def calculer_tension_shunt(courant_a, resistance_ohm):
    return courant_a * resistance_ohm


def calculer_bande_passante_rc(resistance_ohm, capacite_f):
    if resistance_ohm <= 0 or capacite_f <= 0:
        raise ValueError("R et C doivent être positives")

    return 1 / (2 * math.pi * resistance_ohm * capacite_f)


