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

    def __str__(self) -> str:
        return (
            f"Emetteur : {self.nom}\n"
            f"Type de composant : {self.composant}\n"
            f"Modele de propagation : {self.modele_propagation}\n"
            f"Puissance optique : {self.p_optique_w} W\n"
            f"Puissance optique maximale : {self.p_optique_max_w} W\n"
            f"Longueur d'onde : {self.longueur_onde_m} m\n"
            f"Divergence parallele : {self.divergence_parallele_deg} deg\n"
            f"Divergence perpendiculaire : {self.divergence_perpendiculaire_deg} deg\n"
            f"Demi-angle : {self.demi_angle_deg} deg\n"
            f"Courant de seuil : {self.i_th_a} A\n"
            f"Courant de fonctionnement : {self.i_op_a} A\n"
            f"Tension de fonctionnement : {self.v_op_v} V\n"
            f"Tension maximale : {self.vop_max_v} V\n"
            f"Temps de montee : {self.rise_time} s\n"
            f"Temps de descente : {self.fall_time} s\n"
            f"Intensite axiale : {self.intensite_axial_w_sr} W/sr"
        )

    def __repr__(self) -> str:
        return (
            f"Emetteur("
            f"nom={self.nom!r}, "
            f"composant={self.composant!r}, "
            f"modele_propagation={self.modele_propagation!r}, "
            f"p_optique_w={self.p_optique_w}, "
            f"p_optique_max_w={self.p_optique_max_w}, "
            f"longueur_onde_m={self.longueur_onde_m}, "
            f"divergence_parallele_deg={self.divergence_parallele_deg}, "
            f"divergence_perpendiculaire_deg={self.divergence_perpendiculaire_deg}, "
            f"demi_angle_deg={self.demi_angle_deg}, "
            f"i_th_a={self.i_th_a}, "
            f"i_op_a={self.i_op_a}, "
            f"v_op_v={self.v_op_v}, "
            f"vop_max_v={self.vop_max_v}, "
            f"rise_time={self.rise_time}, "
            f"fall_time={self.fall_time}, "
            f"intensite_axial_w_sr={self.intensite_axial_w_sr})")
