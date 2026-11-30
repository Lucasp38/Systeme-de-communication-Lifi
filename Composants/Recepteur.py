class Recepteur:
    def __init__(self, nom : str,surface_active_mm2: float,responsivite_aw : float, lambda_min_nm :float,
                       lambda_max_nm :float, lambda_mesure_nm :float, capacite_junction_pf : float,
                       i_dark_na : float, vr_mesure_v :float, rise_time_ns : float, fall_time_ns :float,
                       frequence_coupure_hz :float):
        self.nom = nom
        self.surface_active_mm2 = surface_active_mm2 * 1e-6
        self.responsivite_aw = responsivite_aw
        self.lambda_min_nm = lambda_min_nm * 1e-9
        self.lambda_max_nm = lambda_max_nm * 1e-9
        self.lambda_mesure_nm = lambda_mesure_nm * 1e-9
        self.capacite_junction_pf = capacite_junction_pf * 1e-12
        self.i_dark = i_dark_na * 1e-9
        self.vr_mesure = vr_mesure_v
        self.rise_time = rise_time_ns * 1e-9
        self.fall_time = fall_time_ns * 1e-9
        self.frequence_coupure_hz = frequence_coupure_hz


    def __str__(self): # Définition de la méthode dunder __str__
        return (f"Emetteur(nom='{self.nom},"
                f"surface_active_mm2={self.surface_active_mm2},"
                f"responsivite_aw={self.responsivite_aw},"
                f"lambda_min_nm={self.lambda_min_nm},"
                f"lambda_max_nm={self.lambda_max_nm},"
                f"lambda_mesure_nm={self.lambda_mesure_nm},"
                f"capacite_junction_pf={self.capacite_junction_pf},"
                f"i_dark={self.i_dark},"
                f"vr_mesure={self.vr_mesure}),"
                f"rise_time={self.rise_time},"
                f"fall_time ={self.fall_time},"
                f"frequence_coupure_hz={self.frequence_coupure_hz}),"
                )

    def __repr__(self): # 2. Idéal pour voir l'objet dans une LISTE ou en mode débogage
        return (f"Emetteur(nom='{self.nom},"
                f"surface_active_mm2={self.surface_active_mm2},"
                f"responsivite_aw={self.responsivite_aw},"
                f"lambda_min_nm={self.lambda_min_nm},"
                f"lambda_max_nm={self.lambda_max_nm},"
                f"lambda_mesure_nm={self.lambda_mesure_nm},"
                f"capacite_junction_pf={self.capacite_junction_pf},"
                f"i_dark={self.i_dark},"
                f"vr_mesure={self.vr_mesure}),"
                f"rise_time={self.rise_time},"
                f"fall_time ={self.fall_time},"
                f"frequence_coupure_hz={self.frequence_coupure_hz}),"
                )