class Emetteur:
    def __init__(self,
                 composant: str,
                 nom: str,
                 modele_propagation: str,
                 p_optique_mw: float,
                 p_optique_max_mw: float,
                 divergence_parallele_deg: float,
                 divergence_perpendiculaire_deg: float,
                 demi_angle_deg: float,
                 longueur_onde_nm: float,
                 i_th_ma: float,
                 i_op_ma: float,
                 i_op_max_ma: float,
                 v_op_v: float,
                 v_op_max_v: float,
                 rise_time_ns: float,
                 fall_time_ns: float,
                 intensite_axial_mw_sr: float):

        self.composant = composant
        self.nom = nom
        self.modele_propagation = modele_propagation

        # Paramètres optiques
        self.p_optique_w = p_optique_mw * 1e-3
        self.p_optique_max_w = p_optique_max_mw * 1e-3
        self.longueur_onde_m = longueur_onde_nm * 1e-9

        self.divergence_parallele_deg = divergence_parallele_deg
        self.divergence_perpendiculaire_deg = divergence_perpendiculaire_deg
        self.demi_angle_deg = demi_angle_deg

        self.intensite_axial_w_sr = intensite_axial_mw_sr * 1e-3

        # Paramètres électriques
        self.i_th_a = i_th_ma * 1e-3
        self.i_op_a = i_op_ma * 1e-3
        self.i_op_max_a = i_op_max_ma * 1e-3

        self.v_op_v = v_op_v
        self.v_op_max_v = v_op_max_v

        # Paramètres dynamiques
        self.rise_time_s = rise_time_ns * 1e-9
        self.fall_time_s = fall_time_ns * 1e-9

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
            f"Tension maximale : {self.v_op_max_v} V\n"
            f"Temps de montee : {self.rise_time_s} s\n"
            f"Temps de descente : {self.fall_time_s} s\n"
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
            f"vop_max_v={self.v_op_max_v}, "
            f"rise_time={self.rise_time_s}, "
            f"fall_time={self.fall_time_s}, "
            f"intensite_axial_w_sr={self.intensite_axial_w_sr})")
