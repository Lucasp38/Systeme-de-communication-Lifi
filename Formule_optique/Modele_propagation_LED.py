# Modele de propagation d'une LED : Modèle de propagation Lambertien
# Pour une LED, la lumière est répartrie selon une distribution angulaire,
# elle est plus intense dans certaine direction que dans d'autres.

import math

def ordre_lambertien(demi_angle_deg:float) -> float:
    """
    Calcule l'ordre lambertien m d'un émetteur optique à partir de son demi-angle d'émission à mi-intensité.
    Celà permet de déterminer la directivité optique de la LED.

    :param demi_angle_deg: Demi angle à mi intensité en °
    :return: Ordre lambertien m sans unité plus mest elevé plus la lumiere est concentré sur un axe.
    """

    angle_rad =math.radians(demi_angle_deg)
    m = -math.log(2)/math.log(math.cos(angle_rad))

    return m

def puissance_recue_led(intensite_axiale_mw_sr: float,
                       surface_active_mm2: float,
                       distance_m: float,
                       demi_angle_deg: float,
                       theta_deg : float = 0 ,
                       psi_deg : float = 0 ) -> float:
    """
    Calcule la puissance optique reçue par une photodiode
    pour un émetteur LED suivant un modèle lambertien.

    :param intensite_axiale_mw_sr: Intensité énergétique
                                  axiale de la LED (mW/sr).
    :param surface_active_mm2: Surface active de la
                               photodiode (mm²).
    :param distance_m: Distance émetteur-récepteur (m).
    :param demi_angle_deg: Demi-angle d'émission
                           à mi-intensité (°).
    :param theta_deg: Angle d'émission de la LED (°).
    :param psi_deg: Angle d'incidence sur la photodiode (°).
    :return: Puissance optique reçue (W).
    """

    if distance_m <= 0:
        raise ValueError("La distance doit être strictement positive.")

    if intensite_axiale_mw_sr < 0 or surface_active_mm2 <= 0:
        raise ValueError("Paramètres physiques invalides.")

    m = ordre_lambertien(demi_angle_deg)

    if abs(theta_deg) >= 90 or abs(psi_deg) >= 90:
        return 0.0

    # Conversion des unités en SI
    intensite_axiale_w_sr = intensite_axiale_mw_sr# * 1e-3
    surface_active_m2 = surface_active_mm2 #* 1e-6

    theta_rad = math.radians(theta_deg)
    psi_rad = math.radians(psi_deg)

    puissance_recue_w = (
        intensite_axiale_w_sr
        * math.cos(theta_rad)**m
        * surface_active_m2
        * math.cos(psi_rad)
        / distance_m**2
    )

    return puissance_recue_w

if __name__ == '__main__':

    p = puissance_recue_led(
        intensite_axiale_mw_sr=3.4,
        surface_active_mm2=7.5,
        distance_m=5.0,
        demi_angle_deg=61
    )

    print(f"Puissance reçue : {p * 1e9:.2f} nW")
