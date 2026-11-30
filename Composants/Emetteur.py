class Emetteur:
    def __init__(self,
                 composant :str,
                 nom : str,
                 modele_propagation :str,
                 p_optique_mw : int,
                 p_optique_max_mw : int,
                 divergence_parallele_deg : float|int ,
                 divergence_perpendiculaire_deg : float|int,
                 demi_angle_deg : float|int,
                 longueur_onde_nm :int,
                 i_th_ma: float,
                 i_op_ma :float,
                 v_op_v : float,
                 v_op_max_v: float,
                 rise_time_ns : float,
                 fall_time_ns : float,
                 intensite_axial_mw_sr : int|float):

        self.composant = composant
        self.nom = nom
        self.modele_propagation = modele_propagation

        self.p_optique_w = p_optique_mw * 1e-3  # P_opt en W
        self.longueur_onde_m = longueur_onde_nm * 1e-9 # Lambda en m
        self.p_optique_max_w = p_optique_max_mw * 1e-3 # P_opt_max en W

        self.divergence_parallele_deg = divergence_parallele_deg
        self.divergence_perpendiculaire_deg = divergence_perpendiculaire_deg
        self.demi_angle_deg = demi_angle_deg

        self.i_th_a = i_th_ma * 1e-3# Courant de seuil en A
        self.i_op_a = i_op_ma * 1e-3 # Courant de fonctionnement en en A

        self.v_op_v = v_op_v  # Tension de fonctionnement
        self.vop_max_v = v_op_max_v

        self.rise_time = rise_time_ns * 1e-9# Temps de montée en ns
        self.fall_time = fall_time_ns * 1e-9 # Temps de descente en ns

        self.intensite_axial_w_sr = intensite_axial_mw_sr * 1e-3

    def __str__(self): # Définition de la méthode dunder __str__
        return (f"Emetteur(nom='{self.nom},"
                f"p_optique_w={self.p_optique_w},"
                f"longueur_onde_m={self.longueur_onde_m},"
                f"divergence_parallele_deg={self.divergence_parallele_deg},"
                f"divergence_perpendiculaire_deg={self.divergence_perpendiculaire_deg},"
                f"i_th_a={self.i_th_a},"
                f"i_op_a={self.i_op_a},"
                f"v_op_v={self.v_op_v},"
                f"rise_time={self.rise_time},"
                f"fall_time={self.fall_time})"
                )

    def __repr__(self): # 2. Idéal pour voir l'objet dans une LISTE ou en mode débogage
        return (f"Emetteur(nom='{self.nom},"
                f"p_optique_mw={self.p_optique_w},"
                f"longueur_onde_nm={self.longueur_onde_m},"
                f"divergence_parallele_deg={self.divergence_parallele_deg},"
                f"divergence_perpendiculaire_deg={self.divergence_perpendiculaire_deg},"
                f"i_th={self.i_th_a},"
                f"i_op={self.i_op_a},"
                f"v_op={self.v_op_v},"
                f"rise_time={self.rise_time},"
                f"fall_time={self.fall_time})"
                )
