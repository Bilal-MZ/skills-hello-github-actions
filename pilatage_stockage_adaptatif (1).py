from ctypes import *
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.optimize import minimize
import tqdm
from time import sleep

lib_path = r'/home/mouzounb/Bureau/cascade_ECS_stock_aval/Code_C/cascade_ECS__stock_aval_ert_rtw/liball.so'


from ctypes import *
lib = cdll.LoadLibrary(lib_path)   


import matplotlib as mpl
mpl.rcParams['date.autoformatter.hour'] = '%d %b %Hh'
mpl.rcParams['date.autoformatter.minute'] = '%d %b %H:%M'




 

 # interface pour échange avec le code en C
if True:

    
    # =======
    # ARG TYPES
    # =======
    
    # -- U --
    
    lib.getU_m_sec.argtypes = (POINTER(c_double), )
    lib.setU_m_sec.argtypes = (POINTER(c_double), )
    
    lib.getU_m_ECS_V3V.argtypes = (POINTER(c_double), )
    lib.setU_m_ECS_V3V.argtypes = (POINTER(c_double), )
    
    lib.getU_m_ch_V3V.argtypes = (POINTER(c_double), )
    lib.setU_m_ch_V3V.argtypes = (POINTER(c_double), )
    
    lib.getU_m_ECS_sout.argtypes = (POINTER(c_double), )
    lib.setU_m_ECS_sout.argtypes = (POINTER(c_double), )
    
    lib.getU_m_ECS_stock.argtypes = (POINTER(c_double), )
    lib.setU_m_ECS_stock.argtypes = (POINTER(c_double), )
    
    lib.getU_m_prim.argtypes = (POINTER(c_double), )
    lib.setU_m_prim.argtypes = (POINTER(c_double), )
    
    lib.getU_T_prim_in.argtypes = (POINTER(c_double), )
    lib.setU_T_prim_in.argtypes = (POINTER(c_double), )
    
    lib.getU_T_edv.argtypes = (POINTER(c_double), )
    lib.setU_T_edv.argtypes = (POINTER(c_double), )
    
    lib.getU_m_ECS_bouc.argtypes = (POINTER(c_double), )
    lib.setU_m_ECS_bouc.argtypes = (POINTER(c_double), )
    # -- Y --
    
    lib.getY_T_avg.argtypes = (POINTER(c_double), )
    lib.setY_T_avg.argtypes = (POINTER(c_double), )
    
    lib.getY_T_sec_in.argtypes = (POINTER(c_double), )
    lib.setY_T_sec_in.argtypes = (POINTER(c_double), )
    
    lib.getY_T_in_ECS.argtypes = (POINTER(c_double), )
    lib.setY_T_in_ECS.argtypes = (POINTER(c_double), )
    
    lib.getY_T_ECS_sec_out.argtypes = (POINTER(c_double), )
    lib.setY_T_ECS_sec_out.argtypes = (POINTER(c_double), )
    
    lib.getY_T_ECS_sec_in.argtypes = (POINTER(c_double), )
    lib.setY_T_ECS_sec_in.argtypes = (POINTER(c_double), )
    
    lib.getY_T_ECS_prim_in.argtypes = (POINTER(c_double), )
    lib.setY_T_ECS_prim_in.argtypes = (POINTER(c_double), )
    
    lib.getY_T_ECS_prim_out.argtypes = (POINTER(c_double), )
    lib.setY_T_ECS_prim_out.argtypes = (POINTER(c_double), )
    
    lib.getY_T_out_ECS.argtypes = (POINTER(c_double), )
    lib.setY_T_out_ECS.argtypes = (POINTER(c_double), )
    
    lib.getY_T_ch_in.argtypes = (POINTER(c_double), )
    lib.setY_T_ch_in.argtypes = (POINTER(c_double), )
    
    lib.getY_T_CH_out.argtypes = (POINTER(c_double), )
    lib.setY_T_CH_out.argtypes = (POINTER(c_double), )
    
    lib.getY_T_prim_out.argtypes = (POINTER(c_double), )
    lib.setY_T_prim_out.argtypes = (POINTER(c_double), )
    
    lib.getY_T_ballon_out.argtypes = (POINTER(c_double), )
    lib.setY_T_ballon_out.argtypes = (POINTER(c_double), )
    
    lib.getY_T_mid.argtypes = (POINTER(c_double), )
    lib.setY_T_mid.argtypes = (POINTER(c_double), )
    
    lib.getY_T_half.argtypes = (POINTER(c_double), )
    lib.setY_T_half.argtypes = (POINTER(c_double), )
    
    lib.getY_T_ECS_n.argtypes = (POINTER(c_double), )
    lib.setY_T_ECS_n.argtypes = (POINTER(c_double), )
    
    lib.getY_m_ch.argtypes = (POINTER(c_double), )
    lib.setY_m_ch.argtypes = (POINTER(c_double), )
    
    lib.getY_T_std.argtypes = (POINTER(c_double), )
    lib.setY_T_std.argtypes = (POINTER(c_double), )
    
    lib.getY_m_ECS.argtypes = (POINTER(c_double), )
    lib.setY_m_ECS.argtypes = (POINTER(c_double), )
    
    lib.getY_Q_ECS_aller.argtypes = (POINTER(c_double), )
    lib.setY_Q_ECS_aller.argtypes = (POINTER(c_double), )
    
    lib.getY_Q_ECS_retour.argtypes = (POINTER(c_double), )
    lib.setY_Q_ECS_retour.argtypes = (POINTER(c_double), )
    
    lib.getY_eff_ech_ECS.argtypes = (POINTER(c_double), )
    lib.setY_eff_ech_ECS.argtypes = (POINTER(c_double), )
    
    lib.getY_Q_ch.argtypes = (POINTER(c_double), )
    lib.setY_Q_ch.argtypes = (POINTER(c_double), )
    
    lib.getY_Q_ech.argtypes = (POINTER(c_double), )
    lib.setY_Q_ech.argtypes = (POINTER(c_double), )
    
    lib.getY_Q_ech_ECS.argtypes = (POINTER(c_double), )
    lib.setY_Q_ech_ECS.argtypes = (POINTER(c_double), )
    
    lib.getY_eff_ech.argtypes = (POINTER(c_double), )
    lib.setY_eff_ech.argtypes = (POINTER(c_double), )
    
    lib.getY_Q_aller.argtypes = (POINTER(c_double), )
    lib.setY_Q_aller.argtypes = (POINTER(c_double), )
    
    lib.getY_Q_retour.argtypes = (POINTER(c_double), )
    lib.setY_Q_retour.argtypes = (POINTER(c_double), )
    
    lib.getY_T_ECS_1.argtypes = (POINTER(c_double), )
    lib.setY_T_ECS_1.argtypes = (POINTER(c_double), )
    
    lib.getY_m_ECS_prim.argtypes = (POINTER(c_double), )
    lib.setY_m_ECS_prim.argtypes = (POINTER(c_double), )
    
    lib.getY_T_sec_out.argtypes = (POINTER(c_double), )
    lib.setY_T_sec_out.argtypes = (POINTER(c_double), )
    
    lib.getY_T_in_emet.argtypes = (POINTER(c_double), )
    lib.setY_T_in_emet.argtypes = (POINTER(c_double), )
    
    lib.getY_T_out_emetteur.argtypes = (POINTER(c_double), )
    lib.setY_T_out_emetteur.argtypes = (POINTER(c_double), )
    
    lib.getY_m_ECS_sec.argtypes = (POINTER(c_double), )
    lib.setY_m_ECS_sec.argtypes = (POINTER(c_double), )
    # -- P --
    
    lib.getP_Chauffagealler_D.argtypes = (POINTER(c_double), )
    lib.setP_Chauffagealler_D.argtypes = (POINTER(c_double), )
    
    lib.getP_Chauffageretour1_D.argtypes = (POINTER(c_double), )
    lib.setP_Chauffageretour1_D.argtypes = (POINTER(c_double), )
    
    lib.getP_ECSaller_D.argtypes = (POINTER(c_double), )
    lib.setP_ECSaller_D.argtypes = (POINTER(c_double), )
    
    lib.getP_ECSretour_D.argtypes = (POINTER(c_double), )
    lib.setP_ECSretour_D.argtypes = (POINTER(c_double), )
    
    lib.getP_Radiateurs_D.argtypes = (POINTER(c_double), )
    lib.setP_Radiateurs_D.argtypes = (POINTER(c_double), )
    
    lib.getP_SubsystemReference_D.argtypes = (POINTER(c_double), )
    lib.setP_SubsystemReference_D.argtypes = (POINTER(c_double), )
    
    lib.getP_SubsystemReference_H.argtypes = (POINTER(c_double), )
    lib.setP_SubsystemReference_H.argtypes = (POINTER(c_double), )
    
    lib.getP_Chauffagealler_L.argtypes = (POINTER(c_double), )
    lib.setP_Chauffagealler_L.argtypes = (POINTER(c_double), )
    
    lib.getP_Chauffageretour1_L.argtypes = (POINTER(c_double), )
    lib.setP_Chauffageretour1_L.argtypes = (POINTER(c_double), )
    
    lib.getP_ECSaller_L.argtypes = (POINTER(c_double), )
    lib.setP_ECSaller_L.argtypes = (POINTER(c_double), )
    
    lib.getP_ECSretour_L.argtypes = (POINTER(c_double), )
    lib.setP_ECSretour_L.argtypes = (POINTER(c_double), )
    
    lib.getP_Radiateurs_L.argtypes = (POINTER(c_double), )
    lib.setP_Radiateurs_L.argtypes = (POINTER(c_double), )
    
    lib.getP_Echangeurrseau_S.argtypes = (POINTER(c_double), )
    lib.setP_Echangeurrseau_S.argtypes = (POINTER(c_double), )
    
    lib.getP_EchangeurECS_S.argtypes = (POINTER(c_double), )
    lib.setP_EchangeurECS_S.argtypes = (POINTER(c_double), )
    
    lib.getP_Radiateurs_T_air.argtypes = (POINTER(c_double), )
    lib.setP_Radiateurs_T_air.argtypes = (POINTER(c_double), )
    
    lib.getP_SubsystemReference_T_amb.argtypes = (POINTER(c_double), )
    lib.setP_SubsystemReference_T_amb.argtypes = (POINTER(c_double), )
    
    lib.getP_Chauffagealler_T_local.argtypes = (POINTER(c_double), )
    lib.setP_Chauffagealler_T_local.argtypes = (POINTER(c_double), )
    
    lib.getP_Chauffageretour1_T_local.argtypes = (POINTER(c_double), )
    lib.setP_Chauffageretour1_T_local.argtypes = (POINTER(c_double), )
    
    lib.getP_ECSaller_T_local.argtypes = (POINTER(c_double), )
    lib.setP_ECSaller_T_local.argtypes = (POINTER(c_double), )
    
    lib.getP_ECSretour_T_local.argtypes = (POINTER(c_double), )
    lib.setP_ECSretour_T_local.argtypes = (POINTER(c_double), )
    
    lib.getP_Radiateurs_U.argtypes = (POINTER(c_double), )
    lib.setP_Radiateurs_U.argtypes = (POINTER(c_double), )
    
    lib.getP_SubsystemReference_U.argtypes = (POINTER(c_double), )
    lib.setP_SubsystemReference_U.argtypes = (POINTER(c_double), )
    
    lib.getP_Echangeurrseau_U.argtypes = (POINTER(c_double), )
    lib.setP_Echangeurrseau_U.argtypes = (POINTER(c_double), )
    
    lib.getP_EchangeurECS_U.argtypes = (POINTER(c_double), )
    lib.setP_EchangeurECS_U.argtypes = (POINTER(c_double), )
    
    lib.getP_SubsystemReference_V_min.argtypes = (POINTER(c_double), )
    lib.setP_SubsystemReference_V_min.argtypes = (POINTER(c_double), )
    
    lib.getP_SubsystemReference_V_var.argtypes = (POINTER(c_double), )
    lib.setP_SubsystemReference_V_var.argtypes = (POINTER(c_double), )
    
    lib.getP_SubsystemReference_eps.argtypes = (POINTER(c_double), )
    lib.setP_SubsystemReference_eps.argtypes = (POINTER(c_double), )
    
    lib.getP_Chauffagealler_m_min.argtypes = (POINTER(c_double), )
    lib.setP_Chauffagealler_m_min.argtypes = (POINTER(c_double), )
    
    lib.getP_Chauffageretour1_m_min.argtypes = (POINTER(c_double), )
    lib.setP_Chauffageretour1_m_min.argtypes = (POINTER(c_double), )
    
    lib.getP_ECSaller_m_min.argtypes = (POINTER(c_double), )
    lib.setP_ECSaller_m_min.argtypes = (POINTER(c_double), )
    
    lib.getP_ECSretour_m_min.argtypes = (POINTER(c_double), )
    lib.setP_ECSretour_m_min.argtypes = (POINTER(c_double), )
    
    lib.getP_Radiateurs_m_min.argtypes = (POINTER(c_double), )
    lib.setP_Radiateurs_m_min.argtypes = (POINTER(c_double), )
    
    lib.getP_SubsystemReference_n.argtypes = (POINTER(c_double), )
    lib.setP_SubsystemReference_n.argtypes = (POINTER(c_double), )
    
    lib.getP_Radiateurs_n_radiateurs.argtypes = (POINTER(c_double), )
    lib.setP_Radiateurs_n_radiateurs.argtypes = (POINTER(c_double), )
    
    lib.getP_Radiateurs_n_tubes.argtypes = (POINTER(c_double), )
    lib.setP_Radiateurs_n_tubes.argtypes = (POINTER(c_double), )
    
    lib.getP_Delay7_InitialCondition.argtypes = (POINTER(c_double), )
    lib.setP_Delay7_InitialCondition.argtypes = (POINTER(c_double), )
    
    lib.getP_Delay3_InitialCondition.argtypes = (POINTER(c_double), )
    lib.setP_Delay3_InitialCondition.argtypes = (POINTER(c_double), )
    
    lib.getP_Delay6_InitialCondition.argtypes = (POINTER(c_double), )
    lib.setP_Delay6_InitialCondition.argtypes = (POINTER(c_double), )
    
    lib.getP_Constant1_Value.argtypes = (POINTER(c_double), )
    lib.setP_Constant1_Value.argtypes = (POINTER(c_double), )
    
    lib.getP_Delay_InitialCondition.argtypes = (POINTER(c_double), )
    lib.setP_Delay_InitialCondition.argtypes = (POINTER(c_double), )
    
    lib.getP_debit1_Value.argtypes = (POINTER(c_double), )
    lib.setP_debit1_Value.argtypes = (POINTER(c_double), )
    
    lib.getP_Delay4_InitialCondition.argtypes = (POINTER(c_double), )
    lib.setP_Delay4_InitialCondition.argtypes = (POINTER(c_double), )
    
    lib.getP_Delay1_InitialCondition.argtypes = (POINTER(c_double), )
    lib.setP_Delay1_InitialCondition.argtypes = (POINTER(c_double), )
    
    lib.getP_Switch_Threshold.argtypes = (POINTER(c_double), )
    lib.setP_Switch_Threshold.argtypes = (POINTER(c_double), )
    
    lib.getP_Delay_InitialCondition_h.argtypes = (POINTER(c_double), )
    lib.setP_Delay_InitialCondition_h.argtypes = (POINTER(c_double), )
    
    lib.getP_Constant_Value.argtypes = (POINTER(c_double), )
    lib.setP_Constant_Value.argtypes = (POINTER(c_double), )
    
    lib.getP_Constant2_Value.argtypes = (POINTER(c_double), )
    lib.setP_Constant2_Value.argtypes = (POINTER(c_double), )
    
    lib.getP_Switch2_Threshold.argtypes = (POINTER(c_double), )
    lib.setP_Switch2_Threshold.argtypes = (POINTER(c_double), )
    
    lib.getP_Constant3_Value.argtypes = (POINTER(c_double), )
    lib.setP_Constant3_Value.argtypes = (POINTER(c_double), )
    
    lib.getP_Constant4_Value.argtypes = (POINTER(c_double), )
    lib.setP_Constant4_Value.argtypes = (POINTER(c_double), )
    
    lib.getP_Switch3_Threshold.argtypes = (POINTER(c_double), )
    lib.setP_Switch3_Threshold.argtypes = (POINTER(c_double), )
    
    lib.getP_Delay_InitialCondition_d.argtypes = (POINTER(c_double), )
    lib.setP_Delay_InitialCondition_d.argtypes = (POINTER(c_double), )
    
    lib.getP_Delay_InitialCondition_p.argtypes = (POINTER(c_double), )
    lib.setP_Delay_InitialCondition_p.argtypes = (POINTER(c_double), )
    
    lib.getP_debit2_Value.argtypes = (POINTER(c_double), )
    lib.setP_debit2_Value.argtypes = (POINTER(c_double), )
    
    lib.getP_Delay_InitialCondition_n.argtypes = (POINTER(c_double), )
    lib.setP_Delay_InitialCondition_n.argtypes = (POINTER(c_double), )
    
    lib.getP_Delay_InitialCondition_du.argtypes = (POINTER(c_double), )
    lib.setP_Delay_InitialCondition_du.argtypes = (POINTER(c_double), )
    
    lib.getP_Delay_InitialCondition_hh.argtypes = (POINTER(c_double), )
    lib.setP_Delay_InitialCondition_hh.argtypes = (POINTER(c_double), )
    
    
    # =======
    # GETTERS
    # =======
    
    # -- U --
    
    def getU_m_sec():
        m_sec = c_double()
        lib.getU_m_sec(byref(m_sec))
        return m_sec.value
    
    def getU_m_ECS_V3V():
        m_ECS_V3V = c_double()
        lib.getU_m_ECS_V3V(byref(m_ECS_V3V))
        return m_ECS_V3V.value
    
    def getU_m_ch_V3V():
        m_ch_V3V = c_double()
        lib.getU_m_ch_V3V(byref(m_ch_V3V))
        return m_ch_V3V.value
    
    def getU_m_ECS_sout():
        m_ECS_sout = c_double()
        lib.getU_m_ECS_sout(byref(m_ECS_sout))
        return m_ECS_sout.value
    
    def getU_m_ECS_stock():
        m_ECS_stock = c_double()
        lib.getU_m_ECS_stock(byref(m_ECS_stock))
        return m_ECS_stock.value
    
    def getU_m_prim():
        m_prim = c_double()
        lib.getU_m_prim(byref(m_prim))
        return m_prim.value
    
    def getU_T_prim_in():
        T_prim_in = c_double()
        lib.getU_T_prim_in(byref(T_prim_in))
        return T_prim_in.value
    
    def getU_T_edv():
        T_edv = c_double()
        lib.getU_T_edv(byref(T_edv))
        return T_edv.value
    
    def getU_m_ECS_bouc():
        m_ECS_bouc = c_double()
        lib.getU_m_ECS_bouc(byref(m_ECS_bouc))
        return m_ECS_bouc.value
    
    def getU():
        res = tuple(func() for func in [getU_m_sec, getU_m_ECS_V3V, getU_m_ch_V3V, getU_m_ECS_sout, getU_m_ECS_stock, getU_m_prim, getU_T_prim_in, getU_T_edv, getU_m_ECS_bouc])
        return res
    # -- Y --
    
    def getY_T_avg():
        T_avg = c_double()
        lib.getY_T_avg(byref(T_avg))
        return T_avg.value
    
    def getY_T_sec_in():
        T_sec_in = c_double()
        lib.getY_T_sec_in(byref(T_sec_in))
        return T_sec_in.value
    
    def getY_T_in_ECS():
        T_in_ECS = c_double()
        lib.getY_T_in_ECS(byref(T_in_ECS))
        return T_in_ECS.value
    
    def getY_T_ECS_sec_out():
        T_ECS_sec_out = c_double()
        lib.getY_T_ECS_sec_out(byref(T_ECS_sec_out))
        return T_ECS_sec_out.value
    
    def getY_T_ECS_sec_in():
        T_ECS_sec_in = c_double()
        lib.getY_T_ECS_sec_in(byref(T_ECS_sec_in))
        return T_ECS_sec_in.value
    
    def getY_T_ECS_prim_in():
        T_ECS_prim_in = c_double()
        lib.getY_T_ECS_prim_in(byref(T_ECS_prim_in))
        return T_ECS_prim_in.value
    
    def getY_T_ECS_prim_out():
        T_ECS_prim_out = c_double()
        lib.getY_T_ECS_prim_out(byref(T_ECS_prim_out))
        return T_ECS_prim_out.value
    
    def getY_T_out_ECS():
        T_out_ECS = c_double()
        lib.getY_T_out_ECS(byref(T_out_ECS))
        return T_out_ECS.value
    
    def getY_T_ch_in():
        T_ch_in = c_double()
        lib.getY_T_ch_in(byref(T_ch_in))
        return T_ch_in.value
    
    def getY_T_CH_out():
        T_CH_out = c_double()
        lib.getY_T_CH_out(byref(T_CH_out))
        return T_CH_out.value
    
    def getY_T_prim_out():
        T_prim_out = c_double()
        lib.getY_T_prim_out(byref(T_prim_out))
        return T_prim_out.value
    
    def getY_T_ballon_out():
        T_ballon_out = c_double()
        lib.getY_T_ballon_out(byref(T_ballon_out))
        return T_ballon_out.value
    
    def getY_T_mid():
        T_mid = c_double()
        lib.getY_T_mid(byref(T_mid))
        return T_mid.value
    
    def getY_T_half():
        T_half = c_double()
        lib.getY_T_half(byref(T_half))
        return T_half.value
    
    def getY_T_ECS_n():
        T_ECS_n = c_double()
        lib.getY_T_ECS_n(byref(T_ECS_n))
        return T_ECS_n.value
    
    def getY_m_ch():
        m_ch = c_double()
        lib.getY_m_ch(byref(m_ch))
        return m_ch.value
    
    def getY_T_std():
        T_std = c_double()
        lib.getY_T_std(byref(T_std))
        return T_std.value
    
    def getY_m_ECS():
        m_ECS = c_double()
        lib.getY_m_ECS(byref(m_ECS))
        return m_ECS.value
    
    def getY_Q_ECS_aller():
        Q_ECS_aller = c_double()
        lib.getY_Q_ECS_aller(byref(Q_ECS_aller))
        return Q_ECS_aller.value
    
    def getY_Q_ECS_retour():
        Q_ECS_retour = c_double()
        lib.getY_Q_ECS_retour(byref(Q_ECS_retour))
        return Q_ECS_retour.value
    
    def getY_eff_ech_ECS():
        eff_ech_ECS = c_double()
        lib.getY_eff_ech_ECS(byref(eff_ech_ECS))
        return eff_ech_ECS.value
    
    def getY_Q_ch():
        Q_ch = c_double()
        lib.getY_Q_ch(byref(Q_ch))
        return Q_ch.value
    
    def getY_Q_ech():
        Q_ech = c_double()
        lib.getY_Q_ech(byref(Q_ech))
        return Q_ech.value
    
    def getY_Q_ech_ECS():
        Q_ech_ECS = c_double()
        lib.getY_Q_ech_ECS(byref(Q_ech_ECS))
        return Q_ech_ECS.value
    
    def getY_eff_ech():
        eff_ech = c_double()
        lib.getY_eff_ech(byref(eff_ech))
        return eff_ech.value
    
    def getY_Q_aller():
        Q_aller = c_double()
        lib.getY_Q_aller(byref(Q_aller))
        return Q_aller.value
    
    def getY_Q_retour():
        Q_retour = c_double()
        lib.getY_Q_retour(byref(Q_retour))
        return Q_retour.value
    
    def getY_T_ECS_1():
        T_ECS_1 = c_double()
        lib.getY_T_ECS_1(byref(T_ECS_1))
        return T_ECS_1.value
    
    def getY_m_ECS_prim():
        m_ECS_prim = c_double()
        lib.getY_m_ECS_prim(byref(m_ECS_prim))
        return m_ECS_prim.value
    
    def getY_T_sec_out():
        T_sec_out = c_double()
        lib.getY_T_sec_out(byref(T_sec_out))
        return T_sec_out.value
    
    def getY_T_in_emet():
        T_in_emet = c_double()
        lib.getY_T_in_emet(byref(T_in_emet))
        return T_in_emet.value
    
    def getY_T_out_emetteur():
        T_out_emetteur = c_double()
        lib.getY_T_out_emetteur(byref(T_out_emetteur))
        return T_out_emetteur.value
    
    def getY_m_ECS_sec():
        m_ECS_sec = c_double()
        lib.getY_m_ECS_sec(byref(m_ECS_sec))
        return m_ECS_sec.value
    
    def getY():
        res = tuple(func() for func in [getY_T_avg, getY_T_sec_in, getY_T_in_ECS, getY_T_ECS_sec_out, getY_T_ECS_sec_in, getY_T_ECS_prim_in, getY_T_ECS_prim_out, getY_T_out_ECS, getY_T_ch_in, getY_T_CH_out, getY_T_prim_out, getY_T_ballon_out, getY_T_mid, getY_T_half, getY_T_ECS_n, getY_m_ch, getY_T_std, getY_m_ECS, getY_Q_ECS_aller, getY_Q_ECS_retour, getY_eff_ech_ECS, getY_Q_ch, getY_Q_ech, getY_Q_ech_ECS, getY_eff_ech, getY_Q_aller, getY_Q_retour, getY_T_ECS_1, getY_m_ECS_prim, getY_T_sec_out, getY_T_in_emet, getY_T_out_emetteur, getY_m_ECS_sec])
        return res
    # -- P --
    
    def getP_Chauffagealler_D():
        Chauffagealler_D = c_double()
        lib.getP_Chauffagealler_D(byref(Chauffagealler_D))
        return Chauffagealler_D.value
    
    def getP_Chauffageretour1_D():
        Chauffageretour1_D = c_double()
        lib.getP_Chauffageretour1_D(byref(Chauffageretour1_D))
        return Chauffageretour1_D.value
    
    def getP_ECSaller_D():
        ECSaller_D = c_double()
        lib.getP_ECSaller_D(byref(ECSaller_D))
        return ECSaller_D.value
    
    def getP_ECSretour_D():
        ECSretour_D = c_double()
        lib.getP_ECSretour_D(byref(ECSretour_D))
        return ECSretour_D.value
    
    def getP_Radiateurs_D():
        Radiateurs_D = c_double()
        lib.getP_Radiateurs_D(byref(Radiateurs_D))
        return Radiateurs_D.value
    
    def getP_SubsystemReference_D():
        SubsystemReference_D = c_double()
        lib.getP_SubsystemReference_D(byref(SubsystemReference_D))
        return SubsystemReference_D.value
    
    def getP_SubsystemReference_H():
        SubsystemReference_H = c_double()
        lib.getP_SubsystemReference_H(byref(SubsystemReference_H))
        return SubsystemReference_H.value
    
    def getP_Chauffagealler_L():
        Chauffagealler_L = c_double()
        lib.getP_Chauffagealler_L(byref(Chauffagealler_L))
        return Chauffagealler_L.value
    
    def getP_Chauffageretour1_L():
        Chauffageretour1_L = c_double()
        lib.getP_Chauffageretour1_L(byref(Chauffageretour1_L))
        return Chauffageretour1_L.value
    
    def getP_ECSaller_L():
        ECSaller_L = c_double()
        lib.getP_ECSaller_L(byref(ECSaller_L))
        return ECSaller_L.value
    
    def getP_ECSretour_L():
        ECSretour_L = c_double()
        lib.getP_ECSretour_L(byref(ECSretour_L))
        return ECSretour_L.value
    
    def getP_Radiateurs_L():
        Radiateurs_L = c_double()
        lib.getP_Radiateurs_L(byref(Radiateurs_L))
        return Radiateurs_L.value
    
    def getP_Echangeurrseau_S():
        Echangeurrseau_S = c_double()
        lib.getP_Echangeurrseau_S(byref(Echangeurrseau_S))
        return Echangeurrseau_S.value
    
    def getP_EchangeurECS_S():
        EchangeurECS_S = c_double()
        lib.getP_EchangeurECS_S(byref(EchangeurECS_S))
        return EchangeurECS_S.value
    
    def getP_Radiateurs_T_air():
        Radiateurs_T_air = c_double()
        lib.getP_Radiateurs_T_air(byref(Radiateurs_T_air))
        return Radiateurs_T_air.value
    
    def getP_SubsystemReference_T_amb():
        SubsystemReference_T_amb = c_double()
        lib.getP_SubsystemReference_T_amb(byref(SubsystemReference_T_amb))
        return SubsystemReference_T_amb.value
    
    def getP_Chauffagealler_T_local():
        Chauffagealler_T_local = c_double()
        lib.getP_Chauffagealler_T_local(byref(Chauffagealler_T_local))
        return Chauffagealler_T_local.value
    
    def getP_Chauffageretour1_T_local():
        Chauffageretour1_T_local = c_double()
        lib.getP_Chauffageretour1_T_local(byref(Chauffageretour1_T_local))
        return Chauffageretour1_T_local.value
    
    def getP_ECSaller_T_local():
        ECSaller_T_local = c_double()
        lib.getP_ECSaller_T_local(byref(ECSaller_T_local))
        return ECSaller_T_local.value
    
    def getP_ECSretour_T_local():
        ECSretour_T_local = c_double()
        lib.getP_ECSretour_T_local(byref(ECSretour_T_local))
        return ECSretour_T_local.value
    
    def getP_Radiateurs_U():
        Radiateurs_U = c_double()
        lib.getP_Radiateurs_U(byref(Radiateurs_U))
        return Radiateurs_U.value
    
    def getP_SubsystemReference_U():
        SubsystemReference_U = c_double()
        lib.getP_SubsystemReference_U(byref(SubsystemReference_U))
        return SubsystemReference_U.value
    
    def getP_Echangeurrseau_U():
        Echangeurrseau_U = c_double()
        lib.getP_Echangeurrseau_U(byref(Echangeurrseau_U))
        return Echangeurrseau_U.value
    
    def getP_EchangeurECS_U():
        EchangeurECS_U = c_double()
        lib.getP_EchangeurECS_U(byref(EchangeurECS_U))
        return EchangeurECS_U.value
    
    def getP_SubsystemReference_V_min():
        SubsystemReference_V_min = c_double()
        lib.getP_SubsystemReference_V_min(byref(SubsystemReference_V_min))
        return SubsystemReference_V_min.value
    
    def getP_SubsystemReference_V_var():
        SubsystemReference_V_var = c_double()
        lib.getP_SubsystemReference_V_var(byref(SubsystemReference_V_var))
        return SubsystemReference_V_var.value
    
    def getP_SubsystemReference_eps():
        SubsystemReference_eps = c_double()
        lib.getP_SubsystemReference_eps(byref(SubsystemReference_eps))
        return SubsystemReference_eps.value
    
    def getP_Chauffagealler_m_min():
        Chauffagealler_m_min = c_double()
        lib.getP_Chauffagealler_m_min(byref(Chauffagealler_m_min))
        return Chauffagealler_m_min.value
    
    def getP_Chauffageretour1_m_min():
        Chauffageretour1_m_min = c_double()
        lib.getP_Chauffageretour1_m_min(byref(Chauffageretour1_m_min))
        return Chauffageretour1_m_min.value
    
    def getP_ECSaller_m_min():
        ECSaller_m_min = c_double()
        lib.getP_ECSaller_m_min(byref(ECSaller_m_min))
        return ECSaller_m_min.value
    
    def getP_ECSretour_m_min():
        ECSretour_m_min = c_double()
        lib.getP_ECSretour_m_min(byref(ECSretour_m_min))
        return ECSretour_m_min.value
    
    def getP_Radiateurs_m_min():
        Radiateurs_m_min = c_double()
        lib.getP_Radiateurs_m_min(byref(Radiateurs_m_min))
        return Radiateurs_m_min.value
    
    def getP_SubsystemReference_n():
        SubsystemReference_n = c_double()
        lib.getP_SubsystemReference_n(byref(SubsystemReference_n))
        return SubsystemReference_n.value
    
    def getP_Radiateurs_n_radiateurs():
        Radiateurs_n_radiateurs = c_double()
        lib.getP_Radiateurs_n_radiateurs(byref(Radiateurs_n_radiateurs))
        return Radiateurs_n_radiateurs.value
    
    def getP_Radiateurs_n_tubes():
        Radiateurs_n_tubes = c_double()
        lib.getP_Radiateurs_n_tubes(byref(Radiateurs_n_tubes))
        return Radiateurs_n_tubes.value
    
    def getP_Delay7_InitialCondition():
        Delay7_InitialCondition = c_double()
        lib.getP_Delay7_InitialCondition(byref(Delay7_InitialCondition))
        return Delay7_InitialCondition.value
    
    def getP_Delay3_InitialCondition():
        Delay3_InitialCondition = c_double()
        lib.getP_Delay3_InitialCondition(byref(Delay3_InitialCondition))
        return Delay3_InitialCondition.value
    
    def getP_Delay6_InitialCondition():
        Delay6_InitialCondition = c_double()
        lib.getP_Delay6_InitialCondition(byref(Delay6_InitialCondition))
        return Delay6_InitialCondition.value
    
    def getP_Constant1_Value():
        Constant1_Value = c_double()
        lib.getP_Constant1_Value(byref(Constant1_Value))
        return Constant1_Value.value
    
    def getP_Delay_InitialCondition():
        Delay_InitialCondition = c_double()
        lib.getP_Delay_InitialCondition(byref(Delay_InitialCondition))
        return Delay_InitialCondition.value
    
    def getP_debit1_Value():
        debit1_Value = c_double()
        lib.getP_debit1_Value(byref(debit1_Value))
        return debit1_Value.value
    
    def getP_Delay4_InitialCondition():
        Delay4_InitialCondition = c_double()
        lib.getP_Delay4_InitialCondition(byref(Delay4_InitialCondition))
        return Delay4_InitialCondition.value
    
    def getP_Delay1_InitialCondition():
        Delay1_InitialCondition = c_double()
        lib.getP_Delay1_InitialCondition(byref(Delay1_InitialCondition))
        return Delay1_InitialCondition.value
    
    def getP_Switch_Threshold():
        Switch_Threshold = c_double()
        lib.getP_Switch_Threshold(byref(Switch_Threshold))
        return Switch_Threshold.value
    
    def getP_Delay_InitialCondition_h():
        Delay_InitialCondition_h = c_double()
        lib.getP_Delay_InitialCondition_h(byref(Delay_InitialCondition_h))
        return Delay_InitialCondition_h.value
    
    def getP_Constant_Value():
        Constant_Value = c_double()
        lib.getP_Constant_Value(byref(Constant_Value))
        return Constant_Value.value
    
    def getP_Constant2_Value():
        Constant2_Value = c_double()
        lib.getP_Constant2_Value(byref(Constant2_Value))
        return Constant2_Value.value
    
    def getP_Switch2_Threshold():
        Switch2_Threshold = c_double()
        lib.getP_Switch2_Threshold(byref(Switch2_Threshold))
        return Switch2_Threshold.value
    
    def getP_Constant3_Value():
        Constant3_Value = c_double()
        lib.getP_Constant3_Value(byref(Constant3_Value))
        return Constant3_Value.value
    
    def getP_Constant4_Value():
        Constant4_Value = c_double()
        lib.getP_Constant4_Value(byref(Constant4_Value))
        return Constant4_Value.value
    
    def getP_Switch3_Threshold():
        Switch3_Threshold = c_double()
        lib.getP_Switch3_Threshold(byref(Switch3_Threshold))
        return Switch3_Threshold.value
    
    def getP_Delay_InitialCondition_d():
        Delay_InitialCondition_d = c_double()
        lib.getP_Delay_InitialCondition_d(byref(Delay_InitialCondition_d))
        return Delay_InitialCondition_d.value
    
    def getP_Delay_InitialCondition_p():
        Delay_InitialCondition_p = c_double()
        lib.getP_Delay_InitialCondition_p(byref(Delay_InitialCondition_p))
        return Delay_InitialCondition_p.value
    
    def getP_debit2_Value():
        debit2_Value = c_double()
        lib.getP_debit2_Value(byref(debit2_Value))
        return debit2_Value.value
    
    def getP_Delay_InitialCondition_n():
        Delay_InitialCondition_n = c_double()
        lib.getP_Delay_InitialCondition_n(byref(Delay_InitialCondition_n))
        return Delay_InitialCondition_n.value
    
    def getP_Delay_InitialCondition_du():
        Delay_InitialCondition_du = c_double()
        lib.getP_Delay_InitialCondition_du(byref(Delay_InitialCondition_du))
        return Delay_InitialCondition_du.value
    
    def getP_Delay_InitialCondition_hh():
        Delay_InitialCondition_hh = c_double()
        lib.getP_Delay_InitialCondition_hh(byref(Delay_InitialCondition_hh))
        return Delay_InitialCondition_hh.value
    
    def getP():
        res = tuple(func() for func in [getP_Chauffagealler_D, getP_Chauffageretour1_D, getP_ECSaller_D, getP_ECSretour_D, getP_Radiateurs_D, getP_SubsystemReference_D, getP_SubsystemReference_H, getP_Chauffagealler_L, getP_Chauffageretour1_L, getP_ECSaller_L, getP_ECSretour_L, getP_Radiateurs_L, getP_Echangeurrseau_S, getP_EchangeurECS_S, getP_Radiateurs_T_air, getP_SubsystemReference_T_amb, getP_Chauffagealler_T_local, getP_Chauffageretour1_T_local, getP_ECSaller_T_local, getP_ECSretour_T_local, getP_Radiateurs_U, getP_SubsystemReference_U, getP_Echangeurrseau_U, getP_EchangeurECS_U, getP_SubsystemReference_V_min, getP_SubsystemReference_V_var, getP_SubsystemReference_eps, getP_Chauffagealler_m_min, getP_Chauffageretour1_m_min, getP_ECSaller_m_min, getP_ECSretour_m_min, getP_Radiateurs_m_min, getP_SubsystemReference_n, getP_Radiateurs_n_radiateurs, getP_Radiateurs_n_tubes, getP_Delay7_InitialCondition, getP_Delay3_InitialCondition, getP_Delay6_InitialCondition, getP_Constant1_Value, getP_Delay_InitialCondition, getP_debit1_Value, getP_Delay4_InitialCondition, getP_Delay1_InitialCondition, getP_Switch_Threshold, getP_Delay_InitialCondition_h, getP_Constant_Value, getP_Constant2_Value, getP_Switch2_Threshold, getP_Constant3_Value, getP_Constant4_Value, getP_Switch3_Threshold, getP_Delay_InitialCondition_d, getP_Delay_InitialCondition_p, getP_debit2_Value, getP_Delay_InitialCondition_n, getP_Delay_InitialCondition_du, getP_Delay_InitialCondition_hh])
        return res
    
    
    # =======
    # SETTERS
    # =======
    
    # -- U --
    
    def setU_m_sec(value):
        m_sec = c_double(value)
        lib.setU_m_sec(byref(m_sec))
    
    def setU_m_ECS_V3V(value):
        m_ECS_V3V = c_double(value)
        lib.setU_m_ECS_V3V(byref(m_ECS_V3V))
    
    def setU_m_ch_V3V(value):
        m_ch_V3V = c_double(value)
        lib.setU_m_ch_V3V(byref(m_ch_V3V))
    
    def setU_m_ECS_sout(value):
        m_ECS_sout = c_double(value)
        lib.setU_m_ECS_sout(byref(m_ECS_sout))
    
    def setU_m_ECS_stock(value):
        m_ECS_stock = c_double(value)
        lib.setU_m_ECS_stock(byref(m_ECS_stock))
    
    def setU_m_prim(value):
        m_prim = c_double(value)
        lib.setU_m_prim(byref(m_prim))
    
    def setU_T_prim_in(value):
        T_prim_in = c_double(value)
        lib.setU_T_prim_in(byref(T_prim_in))
    
    def setU_T_edv(value):
        T_edv = c_double(value)
        lib.setU_T_edv(byref(T_edv))
    
    def setU_m_ECS_bouc(value):
        m_ECS_bouc = c_double(value)
        lib.setU_m_ECS_bouc(byref(m_ECS_bouc))
    
    def setU(values):
        for values_, func in zip(values, [setU_m_sec, setU_m_ECS_V3V, setU_m_ch_V3V, setU_m_ECS_sout, setU_m_ECS_stock, setU_m_prim, setU_T_prim_in, setU_T_edv, setU_m_ECS_bouc]):
            func(values_)
    # -- Y --
    
    def setY_T_avg(value):
        T_avg = c_double(value)
        lib.setY_T_avg(byref(T_avg))
    
    def setY_T_sec_in(value):
        T_sec_in = c_double(value)
        lib.setY_T_sec_in(byref(T_sec_in))
    
    def setY_T_in_ECS(value):
        T_in_ECS = c_double(value)
        lib.setY_T_in_ECS(byref(T_in_ECS))
    
    def setY_T_ECS_sec_out(value):
        T_ECS_sec_out = c_double(value)
        lib.setY_T_ECS_sec_out(byref(T_ECS_sec_out))
    
    def setY_T_ECS_sec_in(value):
        T_ECS_sec_in = c_double(value)
        lib.setY_T_ECS_sec_in(byref(T_ECS_sec_in))
    
    def setY_T_ECS_prim_in(value):
        T_ECS_prim_in = c_double(value)
        lib.setY_T_ECS_prim_in(byref(T_ECS_prim_in))
    
    def setY_T_ECS_prim_out(value):
        T_ECS_prim_out = c_double(value)
        lib.setY_T_ECS_prim_out(byref(T_ECS_prim_out))
    
    def setY_T_out_ECS(value):
        T_out_ECS = c_double(value)
        lib.setY_T_out_ECS(byref(T_out_ECS))
    
    def setY_T_ch_in(value):
        T_ch_in = c_double(value)
        lib.setY_T_ch_in(byref(T_ch_in))
    
    def setY_T_CH_out(value):
        T_CH_out = c_double(value)
        lib.setY_T_CH_out(byref(T_CH_out))
    
    def setY_T_prim_out(value):
        T_prim_out = c_double(value)
        lib.setY_T_prim_out(byref(T_prim_out))
    
    def setY_T_ballon_out(value):
        T_ballon_out = c_double(value)
        lib.setY_T_ballon_out(byref(T_ballon_out))
    
    def setY_T_mid(value):
        T_mid = c_double(value)
        lib.setY_T_mid(byref(T_mid))
    
    def setY_T_half(value):
        T_half = c_double(value)
        lib.setY_T_half(byref(T_half))
    
    def setY_T_ECS_n(value):
        T_ECS_n = c_double(value)
        lib.setY_T_ECS_n(byref(T_ECS_n))
    
    def setY_m_ch(value):
        m_ch = c_double(value)
        lib.setY_m_ch(byref(m_ch))
    
    def setY_T_std(value):
        T_std = c_double(value)
        lib.setY_T_std(byref(T_std))
    
    def setY_m_ECS(value):
        m_ECS = c_double(value)
        lib.setY_m_ECS(byref(m_ECS))
    
    def setY_Q_ECS_aller(value):
        Q_ECS_aller = c_double(value)
        lib.setY_Q_ECS_aller(byref(Q_ECS_aller))
    
    def setY_Q_ECS_retour(value):
        Q_ECS_retour = c_double(value)
        lib.setY_Q_ECS_retour(byref(Q_ECS_retour))
    
    def setY_eff_ech_ECS(value):
        eff_ech_ECS = c_double(value)
        lib.setY_eff_ech_ECS(byref(eff_ech_ECS))
    
    def setY_Q_ch(value):
        Q_ch = c_double(value)
        lib.setY_Q_ch(byref(Q_ch))
    
    def setY_Q_ech(value):
        Q_ech = c_double(value)
        lib.setY_Q_ech(byref(Q_ech))
    
    def setY_Q_ech_ECS(value):
        Q_ech_ECS = c_double(value)
        lib.setY_Q_ech_ECS(byref(Q_ech_ECS))
    
    def setY_eff_ech(value):
        eff_ech = c_double(value)
        lib.setY_eff_ech(byref(eff_ech))
    
    def setY_Q_aller(value):
        Q_aller = c_double(value)
        lib.setY_Q_aller(byref(Q_aller))
    
    def setY_Q_retour(value):
        Q_retour = c_double(value)
        lib.setY_Q_retour(byref(Q_retour))
    
    def setY_T_ECS_1(value):
        T_ECS_1 = c_double(value)
        lib.setY_T_ECS_1(byref(T_ECS_1))
    
    def setY_m_ECS_prim(value):
        m_ECS_prim = c_double(value)
        lib.setY_m_ECS_prim(byref(m_ECS_prim))
    
    def setY_T_sec_out(value):
        T_sec_out = c_double(value)
        lib.setY_T_sec_out(byref(T_sec_out))
    
    def setY_T_in_emet(value):
        T_in_emet = c_double(value)
        lib.setY_T_in_emet(byref(T_in_emet))
    
    def setY_T_out_emetteur(value):
        T_out_emetteur = c_double(value)
        lib.setY_T_out_emetteur(byref(T_out_emetteur))
    
    def setY_m_ECS_sec(value):
        m_ECS_sec = c_double(value)
        lib.setY_m_ECS_sec(byref(m_ECS_sec))
    
    def setY(values):
        for values_, func in zip(values, [setY_T_avg, setY_T_sec_in, setY_T_in_ECS, setY_T_ECS_sec_out, setY_T_ECS_sec_in, setY_T_ECS_prim_in, setY_T_ECS_prim_out, setY_T_out_ECS, setY_T_ch_in, setY_T_CH_out, setY_T_prim_out, setY_T_ballon_out, setY_T_mid, setY_T_half, setY_T_ECS_n, setY_m_ch, setY_T_std, setY_m_ECS, setY_Q_ECS_aller, setY_Q_ECS_retour, setY_eff_ech_ECS, setY_Q_ch, setY_Q_ech, setY_Q_ech_ECS, setY_eff_ech, setY_Q_aller, setY_Q_retour, setY_T_ECS_1, setY_m_ECS_prim, setY_T_sec_out, setY_T_in_emet, setY_T_out_emetteur, setY_m_ECS_sec]):
            func(values_)
    # -- P --
    
    def setP_Chauffagealler_D(value):
        Chauffagealler_D = c_double(value)
        lib.setP_Chauffagealler_D(byref(Chauffagealler_D))
    
    def setP_Chauffageretour1_D(value):
        Chauffageretour1_D = c_double(value)
        lib.setP_Chauffageretour1_D(byref(Chauffageretour1_D))
    
    def setP_ECSaller_D(value):
        ECSaller_D = c_double(value)
        lib.setP_ECSaller_D(byref(ECSaller_D))
    
    def setP_ECSretour_D(value):
        ECSretour_D = c_double(value)
        lib.setP_ECSretour_D(byref(ECSretour_D))
    
    def setP_Radiateurs_D(value):
        Radiateurs_D = c_double(value)
        lib.setP_Radiateurs_D(byref(Radiateurs_D))
    
    def setP_SubsystemReference_D(value):
        SubsystemReference_D = c_double(value)
        lib.setP_SubsystemReference_D(byref(SubsystemReference_D))
    
    def setP_SubsystemReference_H(value):
        SubsystemReference_H = c_double(value)
        lib.setP_SubsystemReference_H(byref(SubsystemReference_H))
    
    def setP_Chauffagealler_L(value):
        Chauffagealler_L = c_double(value)
        lib.setP_Chauffagealler_L(byref(Chauffagealler_L))
    
    def setP_Chauffageretour1_L(value):
        Chauffageretour1_L = c_double(value)
        lib.setP_Chauffageretour1_L(byref(Chauffageretour1_L))
    
    def setP_ECSaller_L(value):
        ECSaller_L = c_double(value)
        lib.setP_ECSaller_L(byref(ECSaller_L))
    
    def setP_ECSretour_L(value):
        ECSretour_L = c_double(value)
        lib.setP_ECSretour_L(byref(ECSretour_L))
    
    def setP_Radiateurs_L(value):
        Radiateurs_L = c_double(value)
        lib.setP_Radiateurs_L(byref(Radiateurs_L))
    
    def setP_Echangeurrseau_S(value):
        Echangeurrseau_S = c_double(value)
        lib.setP_Echangeurrseau_S(byref(Echangeurrseau_S))
    
    def setP_EchangeurECS_S(value):
        EchangeurECS_S = c_double(value)
        lib.setP_EchangeurECS_S(byref(EchangeurECS_S))
    
    def setP_Radiateurs_T_air(value):
        Radiateurs_T_air = c_double(value)
        lib.setP_Radiateurs_T_air(byref(Radiateurs_T_air))
    
    def setP_SubsystemReference_T_amb(value):
        SubsystemReference_T_amb = c_double(value)
        lib.setP_SubsystemReference_T_amb(byref(SubsystemReference_T_amb))
    
    def setP_Chauffagealler_T_local(value):
        Chauffagealler_T_local = c_double(value)
        lib.setP_Chauffagealler_T_local(byref(Chauffagealler_T_local))
    
    def setP_Chauffageretour1_T_local(value):
        Chauffageretour1_T_local = c_double(value)
        lib.setP_Chauffageretour1_T_local(byref(Chauffageretour1_T_local))
    
    def setP_ECSaller_T_local(value):
        ECSaller_T_local = c_double(value)
        lib.setP_ECSaller_T_local(byref(ECSaller_T_local))
    
    def setP_ECSretour_T_local(value):
        ECSretour_T_local = c_double(value)
        lib.setP_ECSretour_T_local(byref(ECSretour_T_local))
    
    def setP_Radiateurs_U(value):
        Radiateurs_U = c_double(value)
        lib.setP_Radiateurs_U(byref(Radiateurs_U))
    
    def setP_SubsystemReference_U(value):
        SubsystemReference_U = c_double(value)
        lib.setP_SubsystemReference_U(byref(SubsystemReference_U))
    
    def setP_Echangeurrseau_U(value):
        Echangeurrseau_U = c_double(value)
        lib.setP_Echangeurrseau_U(byref(Echangeurrseau_U))
    
    def setP_EchangeurECS_U(value):
        EchangeurECS_U = c_double(value)
        lib.setP_EchangeurECS_U(byref(EchangeurECS_U))
    
    def setP_SubsystemReference_V_min(value):
        SubsystemReference_V_min = c_double(value)
        lib.setP_SubsystemReference_V_min(byref(SubsystemReference_V_min))
    
    def setP_SubsystemReference_V_var(value):
        SubsystemReference_V_var = c_double(value)
        lib.setP_SubsystemReference_V_var(byref(SubsystemReference_V_var))
    
    def setP_SubsystemReference_eps(value):
        SubsystemReference_eps = c_double(value)
        lib.setP_SubsystemReference_eps(byref(SubsystemReference_eps))
    
    def setP_Chauffagealler_m_min(value):
        Chauffagealler_m_min = c_double(value)
        lib.setP_Chauffagealler_m_min(byref(Chauffagealler_m_min))
    
    def setP_Chauffageretour1_m_min(value):
        Chauffageretour1_m_min = c_double(value)
        lib.setP_Chauffageretour1_m_min(byref(Chauffageretour1_m_min))
    
    def setP_ECSaller_m_min(value):
        ECSaller_m_min = c_double(value)
        lib.setP_ECSaller_m_min(byref(ECSaller_m_min))
    
    def setP_ECSretour_m_min(value):
        ECSretour_m_min = c_double(value)
        lib.setP_ECSretour_m_min(byref(ECSretour_m_min))
    
    def setP_Radiateurs_m_min(value):
        Radiateurs_m_min = c_double(value)
        lib.setP_Radiateurs_m_min(byref(Radiateurs_m_min))
    
    def setP_SubsystemReference_n(value):
        SubsystemReference_n = c_double(value)
        lib.setP_SubsystemReference_n(byref(SubsystemReference_n))
    
    def setP_Radiateurs_n_radiateurs(value):
        Radiateurs_n_radiateurs = c_double(value)
        lib.setP_Radiateurs_n_radiateurs(byref(Radiateurs_n_radiateurs))
    
    def setP_Radiateurs_n_tubes(value):
        Radiateurs_n_tubes = c_double(value)
        lib.setP_Radiateurs_n_tubes(byref(Radiateurs_n_tubes))
    
    def setP_Delay7_InitialCondition(value):
        Delay7_InitialCondition = c_double(value)
        lib.setP_Delay7_InitialCondition(byref(Delay7_InitialCondition))
    
    def setP_Delay3_InitialCondition(value):
        Delay3_InitialCondition = c_double(value)
        lib.setP_Delay3_InitialCondition(byref(Delay3_InitialCondition))
    
    def setP_Delay6_InitialCondition(value):
        Delay6_InitialCondition = c_double(value)
        lib.setP_Delay6_InitialCondition(byref(Delay6_InitialCondition))
    
    def setP_Constant1_Value(value):
        Constant1_Value = c_double(value)
        lib.setP_Constant1_Value(byref(Constant1_Value))
    
    def setP_Delay_InitialCondition(value):
        Delay_InitialCondition = c_double(value)
        lib.setP_Delay_InitialCondition(byref(Delay_InitialCondition))
    
    def setP_debit1_Value(value):
        debit1_Value = c_double(value)
        lib.setP_debit1_Value(byref(debit1_Value))
    
    def setP_Delay4_InitialCondition(value):
        Delay4_InitialCondition = c_double(value)
        lib.setP_Delay4_InitialCondition(byref(Delay4_InitialCondition))
    
    def setP_Delay1_InitialCondition(value):
        Delay1_InitialCondition = c_double(value)
        lib.setP_Delay1_InitialCondition(byref(Delay1_InitialCondition))
    
    def setP_Switch_Threshold(value):
        Switch_Threshold = c_double(value)
        lib.setP_Switch_Threshold(byref(Switch_Threshold))
    
    def setP_Delay_InitialCondition_h(value):
        Delay_InitialCondition_h = c_double(value)
        lib.setP_Delay_InitialCondition_h(byref(Delay_InitialCondition_h))
    
    def setP_Constant_Value(value):
        Constant_Value = c_double(value)
        lib.setP_Constant_Value(byref(Constant_Value))
    
    def setP_Constant2_Value(value):
        Constant2_Value = c_double(value)
        lib.setP_Constant2_Value(byref(Constant2_Value))
    
    def setP_Switch2_Threshold(value):
        Switch2_Threshold = c_double(value)
        lib.setP_Switch2_Threshold(byref(Switch2_Threshold))
    
    def setP_Constant3_Value(value):
        Constant3_Value = c_double(value)
        lib.setP_Constant3_Value(byref(Constant3_Value))
    
    def setP_Constant4_Value(value):
        Constant4_Value = c_double(value)
        lib.setP_Constant4_Value(byref(Constant4_Value))
    
    def setP_Switch3_Threshold(value):
        Switch3_Threshold = c_double(value)
        lib.setP_Switch3_Threshold(byref(Switch3_Threshold))
    
    def setP_Delay_InitialCondition_d(value):
        Delay_InitialCondition_d = c_double(value)
        lib.setP_Delay_InitialCondition_d(byref(Delay_InitialCondition_d))
    
    def setP_Delay_InitialCondition_p(value):
        Delay_InitialCondition_p = c_double(value)
        lib.setP_Delay_InitialCondition_p(byref(Delay_InitialCondition_p))
    
    def setP_debit2_Value(value):
        debit2_Value = c_double(value)
        lib.setP_debit2_Value(byref(debit2_Value))
    
    def setP_Delay_InitialCondition_n(value):
        Delay_InitialCondition_n = c_double(value)
        lib.setP_Delay_InitialCondition_n(byref(Delay_InitialCondition_n))
    
    def setP_Delay_InitialCondition_du(value):
        Delay_InitialCondition_du = c_double(value)
        lib.setP_Delay_InitialCondition_du(byref(Delay_InitialCondition_du))
    
    def setP_Delay_InitialCondition_hh(value):
        Delay_InitialCondition_hh = c_double(value)
        lib.setP_Delay_InitialCondition_hh(byref(Delay_InitialCondition_hh))
    
    def setP(values):
        for values_, func in zip(values, [setP_Chauffagealler_D, setP_Chauffageretour1_D, setP_ECSaller_D, setP_ECSretour_D, setP_Radiateurs_D, setP_SubsystemReference_D, setP_SubsystemReference_H, setP_Chauffagealler_L, setP_Chauffageretour1_L, setP_ECSaller_L, setP_ECSretour_L, setP_Radiateurs_L, setP_Echangeurrseau_S, setP_EchangeurECS_S, setP_Radiateurs_T_air, setP_SubsystemReference_T_amb, setP_Chauffagealler_T_local, setP_Chauffageretour1_T_local, setP_ECSaller_T_local, setP_ECSretour_T_local, setP_Radiateurs_U, setP_SubsystemReference_U, setP_Echangeurrseau_U, setP_EchangeurECS_U, setP_SubsystemReference_V_min, setP_SubsystemReference_V_var, setP_SubsystemReference_eps, setP_Chauffagealler_m_min, setP_Chauffageretour1_m_min, setP_ECSaller_m_min, setP_ECSretour_m_min, setP_Radiateurs_m_min, setP_SubsystemReference_n, setP_Radiateurs_n_radiateurs, setP_Radiateurs_n_tubes, setP_Delay7_InitialCondition, setP_Delay3_InitialCondition, setP_Delay6_InitialCondition, setP_Constant1_Value, setP_Delay_InitialCondition, setP_debit1_Value, setP_Delay4_InitialCondition, setP_Delay1_InitialCondition, setP_Switch_Threshold, setP_Delay_InitialCondition_h, setP_Constant_Value, setP_Constant2_Value, setP_Switch2_Threshold, setP_Constant3_Value, setP_Constant4_Value, setP_Switch3_Threshold, setP_Delay_InitialCondition_d, setP_Delay_InitialCondition_p, setP_debit2_Value, setP_Delay_InitialCondition_n, setP_Delay_InitialCondition_du, setP_Delay_InitialCondition_hh]):
            func(values_)
    
    
    # =======
    # MAPPERS
    # =======
    
    # -- U --
    
    mapper_U = {0: 'm_sec', 1: 'm_ECS_V3V', 2: 'm_ch_V3V', 3: 'm_ECS_sout', 4: 'm_ECS_stock', 5: 'm_prim', 6: 'T_prim_in', 7: 'T_edv', 8: 'm_ECS_bouc'}
    # -- Y --
    
    mapper_Y = {0: 'T_avg', 1: 'T_sec_in', 2: 'T_in_ECS', 3: 'T_ECS_sec_out', 4: 'T_ECS_sec_in', 5: 'T_ECS_prim_in', 6: 'T_ECS_prim_out', 7: 'T_out_ECS', 8: 'T_ch_in', 9: 'T_CH_out', 10: 'T_prim_out', 11: 'T_ballon_out', 12: 'T_mid', 13: 'T_half', 14: 'T_ECS_n', 15: 'm_ch', 16: 'T_std', 17: 'm_ECS', 18: 'Q_ECS_aller', 19: 'Q_ECS_retour', 20: 'eff_ech_ECS', 21: 'Q_ch', 22: 'Q_ech', 23: 'Q_ech_ECS', 24: 'eff_ech', 25: 'Q_aller', 26: 'Q_retour', 27: 'T_ECS_1', 28: 'm_ECS_prim', 29: 'T_sec_out', 30: 'T_in_emet', 31: 'T_out_emetteur', 32: 'm_ECS_sec'}
    # -- P --
    
    mapper_P = {0: 'Chauffagealler_D', 1: 'Chauffageretour1_D', 2: 'ECSaller_D', 3: 'ECSretour_D', 4: 'Radiateurs_D', 5: 'SubsystemReference_D', 6: 'SubsystemReference_H', 7: 'Chauffagealler_L', 8: 'Chauffageretour1_L', 9: 'ECSaller_L', 10: 'ECSretour_L', 11: 'Radiateurs_L', 12: 'Echangeurrseau_S', 13: 'EchangeurECS_S', 14: 'Radiateurs_T_air', 15: 'SubsystemReference_T_amb', 16: 'Chauffagealler_T_local', 17: 'Chauffageretour1_T_local', 18: 'ECSaller_T_local', 19: 'ECSretour_T_local', 20: 'Radiateurs_U', 21: 'SubsystemReference_U', 22: 'Echangeurrseau_U', 23: 'EchangeurECS_U', 24: 'SubsystemReference_V_min', 25: 'SubsystemReference_V_var', 26: 'SubsystemReference_eps', 27: 'Chauffagealler_m_min', 28: 'Chauffageretour1_m_min', 29: 'ECSaller_m_min', 30: 'ECSretour_m_min', 31: 'Radiateurs_m_min', 32: 'SubsystemReference_n', 33: 'Radiateurs_n_radiateurs', 34: 'Radiateurs_n_tubes', 35: 'Delay7_InitialCondition', 36: 'Delay3_InitialCondition', 37: 'Delay6_InitialCondition', 38: 'Constant1_Value', 39: 'Delay_InitialCondition', 40: 'debit1_Value', 41: 'Delay4_InitialCondition', 42: 'Delay1_InitialCondition', 43: 'Switch_Threshold', 44: 'Delay_InitialCondition_h', 45: 'Constant_Value', 46: 'Constant2_Value', 47: 'Switch2_Threshold', 48: 'Constant3_Value', 49: 'Constant4_Value', 50: 'Switch3_Threshold', 51: 'Delay_InitialCondition_d', 52: 'Delay_InitialCondition_p', 53: 'debit2_Value', 54: 'Delay_InitialCondition_n', 55: 'Delay_InitialCondition_du', 56: 'Delay_InitialCondition_hh'}
    

# liste des entrées, sorties et paramètres
if True:

    pass
    # 
    # ### ENTREES
    # 
    #       voir pilotage
    # 
    # - m_sec
    # - m_ECS_V3V
    # - m_ch_V3V
    # - m_ECS_sout
    # - m_ECS_stock
    # - m_prim
    # - T_prim_in
    # - T_edv
    # - m_ECS_bouc
    # 
    # ### SORTIES
    # 
    #       voir pilotage
    # 
    # - T_avg
    # - T_sec_in
    # - T_in_ECS
    # - T_ECS_sec_out
    # - T_ECS_sec_in
    # - T_ECS_prim_in
    # - T_ECS_prim_out
    # - T_out_ECS
    # - T_ch_in
    # - T_CH_out
    # - T_prim_out
    # - T_ballon_out
    # - T_mid
    # - T_half
    # - T_ECS_n
    # - m_ch
    # - T_std
    # - m_ECS
    # - Q_ECS_aller
    # - Q_ECS_retour
    # - eff_ech_ECS
    # - Q_ch
    # - Q_ech
    # - Q_ech_ECS
    # - eff_ech
    # - Q_aller
    # - Q_retour
    # - T_ECS_1
    # - m_ECS_prim
    # - T_sec_out
    # - T_in_emet
    # - T_out_emetteur
    # - m_ECS_sec
    # 
    # ### PARAMETRES
    # 
    #       obtenir la valeur actuelle: `getP_{nom_parametre}()`
    #       changer de valeur: `setP_{nom_parametre}(valeur)`
    # 
    # - Chauffagealler_D
    # - Chauffageretour1_D
    # - ECSaller_D
    # - ECSretour_D
    # - Radiateurs_D
    # - SubsystemReference_D
    # - SubsystemReference_H
    # - Chauffagealler_L
    # - Chauffageretour1_L
    # - ECSaller_L
    # - ECSretour_L
    # - Radiateurs_L
    # - Echangeurrseau_S
    # - EchangeurECS_S
    # - Radiateurs_T_air
    # - SubsystemReference_T_amb
    # - Chauffagealler_T_local
    # - Chauffageretour1_T_local
    # - ECSaller_T_local
    # - ECSretour_T_local
    # - Radiateurs_U
    # - SubsystemReference_U
    # - Echangeurrseau_U
    # - EchangeurECS_U
    # - SubsystemReference_V_min
    # - SubsystemReference_V_var
    # - SubsystemReference_eps
    # - Chauffagealler_m_min
    # - Chauffageretour1_m_min
    # - ECSaller_m_min
    # - ECSretour_m_min
    # - Radiateurs_m_min
    # - SubsystemReference_n
    # - Radiateurs_n_radiateurs
    # - Radiateurs_n_tubes
    # - Delay7_InitialCondition
    # - Delay3_InitialCondition
    # - Delay6_InitialCondition
    # - Constant1_Value
    # - Delay_InitialCondition
    # - debit1_Value
    # - Delay4_InitialCondition
    # - Delay1_InitialCondition
    # - Switch_Threshold
    # - Delay_InitialCondition_h
    # - Constant_Value
    # - Constant2_Value
    # - Switch2_Threshold
    # - Constant3_Value
    # - Constant4_Value
    # - Switch3_Threshold
    # - Delay_InitialCondition_d
    # - Delay_InitialCondition_p
    # - debit2_Value
    # - Delay_InitialCondition_n
    # - Delay_InitialCondition_du
    # - Delay_InitialCondition_hh

# fonction d'initialisation pour réglage du pas de temps: à appeler en tout début de script
if True:

    lib.initialize.argtypes = (POINTER(c_int), )
    def initialize(time_step: int):
        """Initialise le modèle physique avec le pas de temps `time_step`.
    
        Parameters
        ----------
        time_step : int, secondes
    
        Notes
        -----
        Le pas de temps ne doit pas être régler en dehors de cette fonction
        """
        stepSize0 = c_int(time_step)
        lib.initialize(byref(stepSize0))
    




















"""
A implémenter dans Simulink:
- composant stockage: modifier la précision d'affichage du message de correction débit trop grand
"""


def creer_loi_d_eau(*points: tuple[float, float]): # non important
    """Retourne une fonction par morceaux `func`
    
    Parameters
    -------
    points
        couples de coordonnées (x, y)

    Notes
    -----
    Pour un argument x < x_min, la fonction retourne y_min
    Pour un argument x > x_max, la fonction retourne y_max

    """
    xp = [p[0] for p in points]
    yp = [p[1] for p in points]
    assert np.all(np.diff(xp) > 0)
    points = sorted(points, key=lambda e: e[0])
    func = lambda x : np.interp(x, 
                                xp, 
                                yp) 
    return np.vectorize(func)





# données temporelles
time_step = 15        # ne pas modifier le pas de temps ici: appeler la fonction "initialize"

# sorties de références
P_ch_ref = pd.read_csv('donnees/batiment_1/NO.N.AB.01.Gen.ReEx.001.001_2014_2023.csv').iloc[:, 1].values # demande chauffage [kW/m2]
m_ECS_sout = pd.read_csv('donnees/batiment_1/NO.AB.ts60.cat4.occ34.persday40.res1.csv').iloc[:, 1].values  # soutirage ECS [kg/s] - pdt 60s
T_prim_out_ref = np.full(8760, 85)                                          # fixme: "70" donnée au Listic
T_ECS_in_ref = 60                                     
T_out_ECS_ref = 53
T_out_ECS_sec_ref = 65
T_ballon_bas_ref = 55       # [°C] seuil bas de température bas du ballon
T_ballon_haut_ref = 62      # [°C] seuil haut de température haut du ballon
marge_hyst = 1.5     # [°C] marge d'hystérésis
m_min_stockage = 0.07         # [kg/s] débit minimal de maintien
m_max_stockage = 0.4          # [kg/s] débit maximal de charge
# conditions extérieures
df = pd.read_csv('donnees/batiment_1/TMY_Trondheim_2014_2023.csv')
T_ext =  df['temp_air'].values       # température extérieure [°C]
I_dir =  df['dni'].values     # irradiance directe     [W/m2]
I_diff = df['dhi'].values     # irradiance diffuse     [W/m2]
T_prim_in = creer_loi_d_eau((-10, 140), (15, 100))(T_ext)     # température primaire entrante (=aller) [°C]  
                                                              # sources: 
                                                              # - Guide des préconisations techniques du réseau de chauffage urbain de Grenoble-Alpes Métropole, page 7
                                                              # - Guide technique de conception de  sous-stations de réseaux de chaleur  et de secondaires associés optimisés, page 6

# T_prim_in est moyennée en glissant pour refléter l'incertitude liée au temps de propagation dans le réseau: moyennée sur 4h (mais ici pas de temps horaire)
n_pdt = 4
T_prim_in = pd.Series(T_prim_in).rolling(n_pdt).mean()
T_prim_in = T_prim_in.fillna(T_prim_in.loc[n_pdt-1])
T_prim_in = T_prim_in.values
m_prim = np.full(8760, 0.1)                                      # débit primaire [kg/s]


def get_idx_largest_0_period(arr):
    """Determine the largest 0 period in a 1D array.

    Parameters
    ----------
    arr : np.ndarray, shape (n,)

    Returns
    -------
    (idx1, idx2)
        index of the first (resp last) element of the largest 0 period in `arr``
    """
    assert arr[0] > 0 and arr[-1] > 0  # aucune période nulle en début/fin d'array
    pos_idx = np.nonzero(arr)[0]
    large_gaps_idx_idx = np.argwhere(pos_idx[1:] - pos_idx[:-1]-1)[:, 0]
    m = 0
    m_idx = 0
    for idx in large_gaps_idx_idx:
        if pos_idx[idx+1] - pos_idx[idx] > m:
            m_idx = pos_idx[idx]
            m = pos_idx[idx+1] - pos_idx[idx]

    idx1, idx2 = m_idx + 1, m_idx + m -1
    return idx1, idx2



# passage des données au pas de temps demandé: interpolation linéaire
# optionnel: suppression de la période hors saison de chauffe et décalage temporel pour continuité
# optionnel : sélection d'une partie seulement des données avec `time_share`

time_share = 0.006
assert 0 < time_share <= 1
for idx, var_name in enumerate(['P_ch_ref', 'm_ECS_sout', 'T_prim_out_ref', 'T_ext', 'I_dir', 'I_diff', 'T_prim_in', 'm_prim']):
    var_ = globals()[var_name]

    ### rééchantillonage
    time_step_old = 365 * 24 * 3600 / len(var_)
    assert time_step_old - round(time_step_old) == 0, "Le pas de temps des données chargées n'est pas un nombre entier de secondes"
    print(f"Pas de temps actuel de {var_name} (longueur {len(var_)}): {time_step_old}")
    var_ = np.append(var_, var_[0])   # ajout de la première valeur pour avoir les valeurs de fin en interpolation
    index_ = pd.date_range('01/01/2019', freq=f'{time_step_old}s', periods=len(var_))
    var_ = pd.Series(var_, index=index_).resample(f'{time_step}s').interpolate()
    var_ = var_.iloc[:-1]
    print(f"Pas de temps modifié de {var_name} (longueur {len(var_)}): {365 * 24 * 3600 / len(var_)}\n")

    ### détection de la saison de chauffe
    if var_name == 'P_ch_ref':
        idx1, idx2 = get_idx_largest_0_period(var_.values)
        print(f"\n==> L'été commence le {var_.index[idx1].strftime('%d-%m')} \
                          et termine le {var_.index[idx2].strftime('%d-%m')} \
                          (pas de chauffage)\n")
    
    ### décalage temporel pour continuité
    # l'année démarre en début de saison de chauffage
    # l'année se termine en fin de saison de chauffage
    ###
    # var_ = pd.concat([var_[idx2+1:], var_[:idx1]])   


    ### sélection d'une partie seulement de la série temporelle (time_share): 
    ### les 1/10 des valeurs. Si série réordonnée, s'applique à la série réordonnée
    var_ = var_[:int(len(var_) * time_share)]

    ### enregistrement dans la variable de départ
    globals()[var_name] = var_.values

index_ = var_.index

# d'autres données temporelles
nbr_ts = len(index_)
t_end = nbr_ts * time_step             
time_range = np.arange(0, t_end, time_step)

# pondération multi objectifs: pour le moment, seulement mono objectif (demande chauffage)
coefs = (1, 0, 0, 0)


def calculer_erreur_totale(idx):
    P_ch_modele = sorties[idx]['Q_ch']
    T_prim_out_ = sorties[idx]['T_prim_out']
    T_in_ECS_ = sorties[idx]['T_in_ECS']
    T_out_ECS_ = sorties[idx]['T_out_ECS']
    erreur1 = ((P_ch_modele - P_ch_ref[idx]) / (P_ch_ref[idx]+1)) ** 2 # +1 sinon risque de div par 0
    erreur2 = ((T_prim_out_ - T_prim_out_ref[idx]) / T_prim_out_ref[idx]) ** 2 
    erreur3 = ((T_in_ECS_ - T_ECS_in_ref) / T_ECS_in_ref) ** 2 
    erreur4 = ((T_out_ECS_ - T_out_ECS_ref) / T_out_ECS_ref) ** 2 
    erreur  = coefs[0] * erreur1 + coefs[1] * erreur2 + coefs[2] * erreur3 + coefs[3] * erreur4
    erreurs[idx]['erreur1'] = erreur1
    erreurs[idx]['erreur2'] = erreur2
    erreurs[idx]['erreur3'] = erreur3       # fixme: non tracée en postprocessing
    erreurs[idx]['erreur4'] = erreur4
    erreurs[idx]['erreur'] =  erreur

def executer_modele_phy(idx):
    # conversion du dictionnaire en liste, avec vérification que toutes les entrées sont présentes
    entrees_ = [0] * len(mapper_U)
    for k in range(len(mapper_U)):
        value = entrees[idx].get(mapper_U[k])
        if value is None:
            raise ValueError(f"Pas de temps {idx}: valeur d'entrée {mapper_U[k]} manquante.")
        else:
            entrees_[k] = value
    # envoi entrées vers C 
    setU(entrees_)
    # exécution modèle physique
    lib.cascade_ECS__stock_aval_step() 
    # récupération sorties              
    sorties_ = getY()
    # conversion sorties en dictionnaire et assignation dans conteneur global
    if sorties[idx]:  # dict non vide
        raise IndexError(f"Pas de temps {idx}: une sortie existe déjà.")
    sorties[idx] = {mapper_Y[k]: sorties_[k] for k in range(len(mapper_Y))}


def traiter_consignes(idx):
    executer_modele_phy(idx)
    calculer_erreur_totale(idx)


def proposer_pilotage(idx, pilote):
    pilote.piloter(idx)


def bornage(val, vmin, vmax):
    return max(vmin, min(vmax, val))
class PilotageLoiDEauTemperature:
    """Débit circuit chauffage qui suit une consigne et température sortie V3V loi d'eau (multi segments) par rapport à température extérieure.
    Le pilotage est réalisé en modifiant:
     - m_prim: asservissement pour respect consigne T_sec_out_ref
     - la proportion de m_sec (et m_V3V): respecter la loi d'eau T_ch_in_ref.
     - m_sec et m_V3V (à ratio constant): respecter de la consigne m_ch_ref. A tout moment, le débit chauffage m_ch vérifie m_sec + m_V3V. 

     
     Si m_ch variable, le délai de propagation est variable.
     Le délai de propagation induit un décalage entre puissance consigne et puissance satisfaite car le pilotage n'est pas anticipateur (demande reflétée par la loi d'eau, exploitée en t pour produire les consignes en t)
    """


    def __init__(self):
        T_air = getP_Radiateurs_T_air()   # température de l'air intérieur émetteurs chauffage: 
                                          # si l'eau entre à cette température aucune demande n'est satisfaite, équivalent à un débit nul
        self.T_ch_in_ref = creer_loi_d_eau((-15, 110), (-5, 85), (15, 30), (16, T_air))(T_ext)  # consigne de température de sortie de V3V, i.e. circuit chauffage
        
        # [°C]  température de l'eau sortie sec SST:  dépend de T_ch_in_ref
        self.T_sec_out_ref = np.full(len(T_prim_in), 100)
                                       # np.minimum(np.maximum(self.T_ch_in_ref+5,                                 # fixme: à corriger dans "chauffage_seul"
                                       #            np.full(len(T_prim_in), T_ECS_in_ref+10)),
                                       #            T_prim_in +5)

        self.m_ch_ref = creer_loi_d_eau((-15, 0.175), (15, 0.175), (16, 0))(T_ext)                        # [kg/s] débit circuit chauffage 
        # Calcul du seuil dynamique une seule fois à l'init
        self.T_ECS_in_ref = 60                                     
        self.T_out_ECS_ref = 53
        self.T_out_ECS_sec_ref = 65
        self.m_ECS_bouc = 0.4
        self.dm = 0.0025         # [kg/s] variation élémentaire de débit pour correction 
        self.T_ch_in = 0 
        self.T_ECS_surhot_time_max = 1       # [°C] température de sortie V3V du pdt précédent 
        self.m_ECS_stock_maintien=0.1, # Débit de stockage en maintien (kg/s)
        self.m_ECS_stock_charge=0.4,   # Débit de stockage max pour anticiper (kg/s)
        self.quantile=80,        # Quantile pour seuil d’anticipation
        self.horizon=120           # Horizon d’anticipation (nb de pas de temps 120*15 = 1800 s = 30 min)
        self.seuil = np.percentile(m_ECS_sout, self.quantile)
        self.alpha = 0.6
        self.T_ballon_bas_ref = 55       # [°C] seuil bas de température bas du ballon
        self.T_ballon_haut_ref = 62      # [°C] seuil haut de température haut du ballon
        self.marge_hyst = 1.5     # [°C] marge d'hystérésis
        self.m_min_stockage = 0.07         # [kg/s] débit minimal de maintien
        self.m_max_stockage = 0.4
        self.etat_stock = "maintien" 
    def piloter(self, idx):
        
        entrees[idx]['m_ECS_stock'] = self.m_min_stockage   
        entrees[idx]['m_ECS_bouc'] = 0.4 
        entrees[idx]['T_prim_in'] = T_prim_in[idx]
        entrees[idx]['m_ECS_sout'] = m_ECS_sout[idx] # m_sout_ref[idx] # 0.1 * (np.sin(idx/(len(self.T_ch_in_ref)) * 2 * np.pi) + 1) / 2 + 0.05 # 0.25

        # print(entrees[idx]['m_ECS_sout'])
        entrees[idx]['T_edv'] = 10
        #entrees[idx]['m_ECS'] = 0.38        # fixme: temporaire
        

        
        if idx == 0:                            # pas d'historique de mesure des températures, donc supposition de débits 
            entrees[idx]['m_sec'] = self.m_ch_ref[idx] / 2
            entrees[idx]['m_ch_V3V'] = self.m_ch_ref[idx] / 2
            entrees[idx]['m_ECS_stock'] = 0.1 
            entrees[idx]['m_ECS_V3V'] = 0.1
            entrees[idx]['m_prim'] = m_prim[idx]
            entrees[idx]['m_ECS_bouc'] = 0.4 
            entrees[idx]['m_ECS_sout'] = m_ECS_sout[idx]  


        else:

            #### chauffage
            if self.m_ch_ref[idx] == 0:    # absence de demande supposée, débit nul
                entrees[idx]['m_sec'] = 1
                entrees[idx]['m_ch_V3V'] = 0

            elif self.m_ch_ref[idx-1] == 0: # en t, demande existante supposée, mais pas en t-1,
                                                         # donc les mesures du pdt précédent (t-1) sont erronées pour prévoir ce pdt (t). 
                                                         # On suppose un fort débit m_V3V car
                                                         # ces conditions correspondent souvent à l'été où la demande est faible
                entrees[idx]['m_sec'] = self.m_ch_ref[idx] * 0.8
                entrees[idx]['m_ch_V3V'] = self.m_ch_ref[idx] * 0.2

            else:                     

                # réglage départ chauffage               # cas général
                self.T_ch_in = (entrees[idx-1]['m_sec']*sorties[idx-1]['T_ECS_prim_out'] + entrees[idx-1]['m_ch_V3V']*sorties[idx-1]['T_CH_out'])/self.m_ch_ref[idx-1] 
                if self.T_ch_in < self.T_ch_in_ref[idx]:
                    dm_ = min(entrees[idx-1]['m_ch_V3V'], self.dm)       # on ne peut soustraire plus de débit que ce qui est disponible
                    entrees[idx]['m_sec'] = entrees[idx-1]['m_sec'] + dm_       # température trop faible, un peu plus d'eau chaude
                    entrees[idx]['m_ch_V3V'] = entrees[idx-1]['m_ch_V3V'] - dm_     
                else:
                    dm_ = min(entrees[idx-1]['m_sec'], self.dm)
                    entrees[idx]['m_sec'] = entrees[idx-1]['m_sec'] - dm_        # température trop élevée, un peu moins d'eau chaude
                    entrees[idx]['m_ch_V3V'] = entrees[idx-1]['m_ch_V3V'] + dm_

            # mise à l'échelle des débits chauffage
            #if (entrees[idx]['m_sec']+entrees[idx]['m_ch_V3V']) != 0:
                #ratio_m_ch = self.m_ch_ref[idx] / (entrees[idx]['m_sec']+entrees[idx]['m_ch_V3V'])      # mise à l'échelle des débits pour respect consigne
                #entrees[idx]['m_sec'] *= ratio_m_ch
                #entrees[idx]['m_ch_V3V'] *= ratio_m_ch
            # --- ECS : gestion stockage aval ---
            # Mode charge/décharge inspiré du code amont mais adapté à la topologie aval
                # Cas principal : on regarde la température en entrée ECS
    
            # 3. Anticipation sur la charge du ballon ECS
            # Horizon d’anticipation : on regarde la demande statistique sur les prochaines heures
            

            # Prévision simple de la demande
            demande_future = m_ECS_sout[idx:idx+self.horizon].sum() if idx+self.horizon < len(m_ECS_sout) else m_ECS_sout[idx:].sum()
            # Logique charge/décharge/hystérésis
            if self.etat_stock == "charge":
                # On décharge si trop chaud en haut (avec marge)
                if sorties[idx-1]['T_ECS_n'] > T_ballon_haut_ref + marge_hyst or entrees[idx]['m_ECS_sout'] >= self.seuil:
                    self.etat_stock = "decharge"
                # Sinon on continue de charger si besoin en bas
                elif sorties[idx-1]['T_ECS_1'] < T_ballon_bas_ref - marge_hyst:
                    self.etat_stock = "charge"
                # Sinon, maintien
                else:
                    self.etat_stock = "maintien"

            elif self.etat_stock == "decharge":
                # Si le haut du ballon est redevenu raisonnable, on repasse en maintien
                if sorties[idx-1]['T_ECS_n'] < T_ballon_haut_ref - marge_hyst:
                    self.etat_stock = "maintien"
                # Si le bas est trop froid malgré la décharge, on arrête la décharge
                elif sorties[idx-1]['T_ECS_1'] < (T_ballon_bas_ref - marge_hyst) or (demande_future < self.seuil) :
                    self.etat_stock = "charge"

            elif self.etat_stock == "maintien":
                # On charge si bas trop froid
                if sorties[idx-1]['T_ECS_1'] < ( T_ballon_bas_ref - marge_hyst ) or (demande_future > self.seuil):
                    self.etat_stock = "charge"
                # On décharge si haut trop chaud
                elif sorties[idx-1]['T_ECS_n'] > (T_ballon_haut_ref + marge_hyst) :
                    self.etat_stock = "decharge"

            # Calcul du débit cible selon l'état
            if self.etat_stock == "charge":
                # Charge adaptative selon la demande prévue
                facteur_charge = min(1.0, demande_future / (self.horizon * 0.25))
                m_cible = m_min_stockage + (m_max_stockage - m_min_stockage) * facteur_charge
            elif self.etat_stock == "decharge":
                # Décharge rapide (débit négatif)
                m_cible = -m_max_stockage
            else:
                # Maintien minimal
                m_cible = m_min_stockage

            # Lissage
            entrees[idx]['m_ECS_stock'] = bornage(self.alpha * entrees[idx-1]['m_ECS_stock'] + (1 - self.alpha) * m_cible, -0.4, 0.4)
            # On borne le débit entre -M_MAX et +M_MAX
            #m_ECS_stock = max(-M_MAX, min(M_MAX, m_ECS_stock))

            #entrees[idx]['m_ECS_stock'] = m_ECS_stock
            #self.m_ECS_stock_prec = m_ECS_stock
         
            # --- Mélangeur ECS (V3V) ---
            if sorties[idx-1]['T_ECS_sec_out'] < self.T_out_ECS_sec_ref:
                E = sorties[idx-1]['T_ECS_sec_out'] - self.T_out_ECS_sec_ref
                if E < 5:
                    consigne_sec = 0.8
                    consigne_V3V = 0.2
                else:
                    consigne_sec = 0.2
                    consigne_V3V = 0.8 
                entrees[idx]['m_sec'] = bornage(self.alpha * entrees[idx-1]['m_sec'] + (1 - self.alpha) * consigne_sec,0,2)
                entrees[idx]['m_ECS_V3V'] = bornage(self.alpha * entrees[idx-1]['m_ECS_V3V'] + (1 - self.alpha) * consigne_V3V,0,2)
            else :
                entrees[idx]['m_sec'] = bornage(entrees[idx-1]['m_sec'] , 0, 2)
                entrees[idx]['m_ECS_V3V'] = bornage(entrees[idx-1]['m_ECS_V3V'], 0, 2)
            # --- Primaire ---
            if entrees[idx]['m_sec'] > 0:
                if sorties[idx-1]['T_sec_out'] < self.T_sec_out_ref[idx]:
                    entrees[idx]['m_prim'] = bornage(
                        entrees[idx-1]['m_prim'] + self.dm, 0, 2)
                else:
                    entrees[idx]['m_prim'] = bornage(
                        entrees[idx-1]['m_prim'] - self.dm, 0, 2)
            else:
                entrees[idx]['m_prim'] = 0

             # --- Gestion sécurité surchauffe, avec décharge contrôlée et alarme ---
            # Si la température ECS en entrée dépasse 70°C (seuil de surchauffe)
            if sorties[idx-1]['T_in_ECS'] > 70:  
                self.surhot_counter += 1  # On incrémente le compteur de cycles consécutifs en surchauffe
                consigne_charge = 0.001
                consigne_decharge = -0.001
                # Décharge forcée si la surchauffe dure trop longtemps
                if self.surhot_counter >= self.T_ECS_surhot_time_max:  
                    # Si le nombre de cycles en surchauffe atteint le seuil maximal autorisé :
                    # -> On considère que la situation devient critique, il faut agir énergiquement
                    entrees[idx]['m_ECS_stock'] = 0 # arretet la charge/décharge  
                    # On force la décharge maximale du ballon ECS (débit négatif), 
                                                                        # pour évacuer de la chaleur même en l'absence de demande utilisateur

                else:
                    # Si la surchauffe vient de commencer ou n'est pas encore persistante :
                    # On réduit progressivement la charge/décharge stock pour calmer la situation sans brutalité
                    if entrees[idx-1]['m_ECS_stock'] > 0:
                        # Si on est en charge du ballon, on réduit le débit de charge petit à petit
                        entrees[idx]['m_ECS_stock'] = bornage(self.alpha * entrees[idx-1]['m_ECS_stock'] + (1 - self.alpha) * consigne_charge, -0.4, 0.4)
                    elif entrees[idx-1]['m_ECS_stock'] < 0:
                        # Si on est déjà en décharge, on réduit la décharge (on se rapproche de zéro) progressivement
                        entrees[idx]['m_ECS_stock'] = bornage(self.alpha * entrees[idx-1]['m_ECS_stock'] + (1 - self.alpha) * consigne_decharge, -0.4, 0.4)

                # On doit toujours recalculer et borner le débit secondaire ECS après toute modification du stock
                #sorties[idx]['m_ECS_sec'] = bornage(entrees[idx]['m_ECS_sout'] + entrees[idx]['m_ECS_bouc'] + entrees[idx]['m_ECS_stock'],0, 2)

                # Pour refroidir l'ensemble du réseau ECS : 
                # on oriente le débit secondaire ECS au maximum (80%) vers la V3V (eau "froide" ou retour), et on prend le rest de la voie directe "dir"
                entrees[idx]['m_ECS_V3V'] = entrees[idx-1]['m_ECS_V3V']*0.8  # 80% du débit sur la voie V3V
                entrees[idx]['m_sec'] = entrees[idx-1]['m_sec']*0.2  # 20% sur la voie directe

            else:
                self.surhot_counter = 0  # Si la température ECS est redescendue sous le seuil, on remet le compteur de surchauffe à zéro
def piloter():

    initialize(time_step) 
    setP_Chauffagealler_m_min(0.1)
    setP_Chauffageretour1_m_min(0.1)
    setP_ECSaller_m_min(0.1)
    setP_ECSretour_m_min(0.1)
    setP_Radiateurs_m_min(0.1)

    pilote = PilotageLoiDEauTemperature()

    for idx in tqdm.tqdm(range(nbr_ts)): #, miniters=5000):
        entrees[idx] = {}
        sorties[idx] = {}
        erreurs[idx] = {}
        proposer_pilotage(idx, pilote)
        traiter_consignes(idx)   

def posttraiter(plot=True):
    global entrees, sorties, erreurs
    entrees = pd.DataFrame.from_dict(entrees, orient='index')
    entrees.index = index_
    entrees = entrees.sort_index()          # pour que le 1er janvier soit bien au début
    entrees.columns = [f'{c} (in)' for c in entrees.columns]


    sorties = pd.DataFrame.from_dict(sorties, orient='index')
    l1 = f"P_chauffage_ref (coef={coefs[0]})"
    sorties[l1] = P_ch_ref
    l2 = f"T_prim_out_ref (coef={coefs[1]})"
    sorties[l2] = T_prim_out_ref
    l3 = f"T_ECS_in_ref (coef={coefs[2]})"
    sorties[l3] = T_ECS_in_ref
    l4 = f"T_out_ECS_ref (coef={coefs[3]})"
    sorties[l4] = T_out_ECS_ref
    sorties.index = index_
    sorties = sorties.sort_index()          # pour que le 1er janvier soit bien au début
    erreurs = pd.DataFrame.from_dict(erreurs, orient='index')
    erreurs.index = index_
    erreurs = erreurs.sort_index()          # pour que le 1er janvier soit bien au début

    print(f'Reference - demande       : L_moyen: {erreurs.loc[:,'erreur1'].mean():.3f}')
    print(f'Reference - température   : L_moyen: {erreurs.loc[:,'erreur2'].mean():.3f}')
    print(f'Reference - température endtree ECS  : L_moyen: {erreurs.loc[:,'erreur3'].mean():.3f}')
    print(f'Reference - température de sortie ECS  : L_moyen: {erreurs.loc[:,'erreur4'].mean():.3f}')
    # print(sorties.iloc[1000].T)
    # print(entrees.iloc[1000].T)

    # Nettoyage si besoin
 
    slice_ = slice(None)

    # sorties
    
    if plot:
        # 1. Erreurs (conservé identique)
        sr = erreurs.iloc[slice_, 2]
        ax = sr.plot()
        ax.set_ylim((0, 1))
        ax = pd.Series(sr.sort_values().values, index=sr.index).plot(title='Erreur de pilotage', color='red', secondary_y=True, figsize=(16, 9))
        ax.set_yscale('log')
        fig = ax.get_figure()
        fig.canvas.manager.set_window_title('Erreurs')
        fig.tight_layout()
         # 1. T_prim_in et T_prim_out
        fig1, ax1 = plt.subplots(figsize=(16, 5))
        entrees.iloc[slice_][['T_prim_in (in)']].plot(ax=ax1, label='T_prim_in', color='b')
        sorties.iloc[slice_][['T_prim_out']].plot(ax=ax1, label='T_prim_out', color='r')
        ax1.set_title('Températures primaire (entrée et sortie)')
        ax1.set_ylabel('Température [°C]')
        ax1.legend()
        fig1.tight_layout()
        fig1.canvas.manager.set_window_title('T_prim_in et T_prim_out')

        # 2. T_sec_in et T_sec_out
        fig2, ax2 = plt.subplots(figsize=(16, 5))
        sorties.iloc[slice_][['T_sec_in']].plot(ax=ax2, label='T_sec_in', color='b')
        sorties.iloc[slice_][['T_sec_out']].plot(ax=ax2, label='T_sec_out', color='r')
        ax2.set_title('Températures secondaire (entrée et sortie)')
        ax2.set_ylabel('Température [°C]')
        ax2.legend()
        fig2.tight_layout()
        fig2.canvas.manager.set_window_title('T_sec_in et T_sec_out')
        # 2. T_in_emet et T_out_emetteur
        fig3, ax3 = plt.subplots(figsize=(16, 5))
        sorties.iloc[slice_][['T_in_emet']].plot(ax=ax3, label='T_in_emet', color='b')
        sorties.iloc[slice_][['T_out_emetteur']].plot(ax=ax3, label='T_out_emetteur', color='r')
        ax3.set_title('Températures emetteurs (entrée et sortie)')
        ax3.set_ylabel('Température [°C]')
        ax3.legend()
        fig3.tight_layout()
        fig3.canvas.manager.set_window_title('T_in_emetteur et T_out_emetteur')
         # 2. T_ECS_sec_in et T_ECS_sec_out
        fig4, ax4 = plt.subplots(figsize=(16, 5))
        sorties.iloc[slice_][['T_ECS_sec_in']].plot(ax=ax4, label='T_ECS_sec_in', color='b')
        sorties.iloc[slice_][['T_ECS_sec_out']].plot(ax=ax4, label='T_ECS_sec_out', color='r')
        ax4.set_title('Températures secondaire coté échangeur ECS(entrée et sortie)')
        ax4.set_ylabel('Température [°C]')
        ax4.legend()
        fig4.tight_layout()
        fig4.canvas.manager.set_window_title('T_sec_in et T_sec_out')
        # 3. T_ECS_prim_in et T_ECS_prim_out
        fig5, ax5 = plt.subplots(figsize=(16, 5))
        sorties.iloc[slice_][['T_ECS_prim_in']].plot(ax=ax5, label='T_ECS_prim_in', color='b')
        sorties.iloc[slice_][['T_ECS_prim_out']].plot(ax=ax5, label='T_ECS_prim_out', color='r')
        ax5.set_title('Températures primaire ECS (entrée et sortie)')
        ax5.set_ylabel('Température [°C]')
        ax5.legend()
        fig5.tight_layout()
        fig5.canvas.manager.set_window_title('T_ECS_prim_in et T_ECS_prim_out')

        # 4. Groupe températures ECS
        fig, ax = plt.subplots(figsize=(16, 5))
        sorties[['T_in_ECS', 'T_out_ECS']].plot(ax=ax)
        ax.set_title('Températures ECS (entrée/sortie)')
        ax.set_ylabel('Température [°C]')
        ax.legend()
        fig.tight_layout()
        fig.canvas.manager.set_window_title('Températures ECS')

        # 5. Groupe débits ECS
        fig, ax = plt.subplots(figsize=(16, 5))
        entrees['m_ECS_bouc (in)'].plot(ax=ax, label='m_ECS_bouc (in)', color='b')
        entrees['m_ECS_sout (in)'].plot(ax=ax, label='m_ECS_sout (in)', color='r')
        sorties[['m_ECS']].plot(ax=ax, label='m_ECS', color='g')
        ax.set_title('Débits ECS')
        ax.set_ylabel('Débit [kg/s]')
        ax.legend()
        fig.tight_layout()
        fig.canvas.manager.set_window_title('Débits ECS')

        # 6. Groupe mélangeur ECS (et primaire)
        fig, ax = plt.subplots(figsize=(16, 5))
        entrees[['m_ECS_V3V (in)', 'm_sec (in)']].plot(ax=ax)
        # Pour le primaire, il faut voir comment la variable s'appelle dans sorties, sinon adapte :
        if 'm_ECS_prim' in sorties.columns:
            sorties[['m_ECS_prim']].plot(ax=ax)
        else:
            print("m_ECS_prim non trouvé dans sorties")
        ax.set_title('Débits mélangeur ECS et primaire')
        ax.set_ylabel('Débit [kg/s]')
        ax.legend()
        fig.tight_layout()
        fig.canvas.manager.set_window_title('Débits mélangeur ECS et primaire')

        # 7. Groupe stockage ECS
        fig, ax = plt.subplots(figsize=(16, 5))
        sorties['m_ECS_sec'].plot(ax=ax, label='m_ECS_sec', color='b')
        entrees[ 'm_ECS_bouc (in)'].plot(ax=ax, label='m_ECS_bouc(in)', color='g')
        entrees['m_ECS_stock (in)'].plot(ax=ax, label='m_ECS_stock(in)', color='r')
        ax.set_title('Débits stockage ECS')
        ax.set_ylabel('Débit [kg/s]')
        ax.legend()
        fig.tight_layout()
        fig.canvas.manager.set_window_title('Débits stockage ECS')

        # 5. Groupe températures ballon ECS (haut/bas)
        fig, ax = plt.subplots(figsize=(16, 5))
        sorties[['T_ECS_1', 'T_ECS_n']].plot(ax=ax)
        ax.set_title('Températures ballon ECS (haut / bas)')
        ax.set_ylabel('Température [°C]')
        ax.legend()
        fig.tight_layout()
        fig.canvas.manager.set_window_title('Températures ballon ECS')

        # 2. Chauffage - Version améliorée
        fig_ch, axes = plt.subplots(3, 1, figsize=(16, 12), sharex=True)
        
        # a. Températures
        sorties.iloc[slice_][['T_CH_out', 'T_ch_in']].plot(ax=axes[0], color=['r', 'b'], title='Températures circuit chauffage')
        sorties.iloc[slice_][['T_out_emetteur', 'T_in_emet']].plot(ax=axes[1], color=['g', 'm'], title='Températures émetteurs')
        
        # b. Puissances (Q_ch, Q_aller, Q_retour)
        sorties.iloc[slice_][['Q_ch', 'Q_aller', 'Q_retour']].plot(
            ax=axes[2], 
            color=['k', 'c', 'y'],
            title='Puissances chauffage'
        )
        axes[2].set_ylabel('W')
        
        fig_ch.canvas.manager.set_window_title('Chauffage')
        fig_ch.tight_layout()

        # 3. Bouclage ECS - Version corrigée
        #fig_bouc, (ax1, ax2) = plt.subplots(2, 1, figsize=(16, 9), sharex=True)
        
        # Températures
        #sorties.iloc[slice_][['T_ECS_in', 'T_out_ECS']].plot(ax=ax1, style=['-r', '--b'], title='Températures bouclage ECS')
        
        # Débits combinés
        #sorties.iloc[slice_]['m_ECS'].plot(ax=ax2, color='blue', label='m_ECS (sortie)')
        #entrees.iloc[slice_][['m_ECS_bouc (in)', 'm_ECS_sout (in)']].plot(
            #ax=ax2, 
            #style=[':g', '-.r'], 
            #title='Débits bouclage ECS')
        #ax2.legend()
        
        #fig_bouc.canvas.manager.set_window_title('Bouclage ECS')
        #fig_bouc.tight_layout()

        # 4. Échangeur SST (conservé identique)
        fig_sst, axes = plt.subplots(3, 1, figsize=(16, 9), sharex=True)
        # Températures
        #entrees.iloc[slice_][['T_prim_in (in)']].plot(ax=axes[0], color='r')
        #sorties.iloc[slice_][['T_prim_out', 'T_sec_in', 'T_sec_out']].plot(
            #ax=axes[0], 
            #color=['m', 'g', 'b'],
            #title='Températures échangeur SST')
        # Débits
        entrees.iloc[slice_][['m_prim (in)']].plot(ax=axes[1], color='k')
        #entrees.iloc[slice_][['m_sec']].plot(ax=axes[1], color='c', title='Débits')
        #sorties.iloc[slice_][['m_ch']].plot(ax=axes[1], color='g', title='Débits')
        # Puissance
        sorties.iloc[slice_][['Q_ech']].plot(ax=axes[2], color='r', title='Puissance échangée')
        
        fig_sst.canvas.manager.set_window_title('Echangeur SST')
        fig_sst.tight_layout()

        # 5. Échangeur ECS (conservé identique)
        fig_ecs, axes = plt.subplots(3, 1, figsize=(16, 9), sharex=True)
        # Températures
        #sorties.iloc[slice_][['T_ECS_prim_in', 'T_ECS_prim_out']].plot(
            #ax=axes[0], 
            #color=['r', 'm'],
            #title='Températures primaire')
        #sorties.iloc[slice_][['T_ECS_sec_in', 'T_ECS_in']].plot(
            #ax=axes[0], 
            #color=['g', 'b'],
            #title='Températures secondaire')
        # Débits
        #entrees.iloc[slice_][['m_ECS_V3V (in)']].plot(ax=axes[1], color='r')
        #sorties.iloc[slice_][['m_ECS_prim', 'm_ECS']].plot(
            #ax=axes[1], 
            #color=['m', 'g'],
            #title='Débits')
        # Puissance
        fig_QECS, axes = plt.subplots(2, 1, figsize=(16, 9), sharex=True)
        sorties.iloc[slice_][['Q_ECS_aller', 'Q_ECS_retour']].plot(ax=axes[0], color=['c', 'b'], title='Puissance ECS perdue')
        # Puissance
        sorties.iloc[slice_][['Q_ech_ECS']].plot(ax=axes[1], color='r', title='Puissance ECS échangée')

        fig_QECS.canvas.manager.set_window_title('Echangeur SST')
        fig_QECS.tight_layout()
        fig, ax = plt.subplots(figsize=(16, 5))
        #sorties[['Q_ech_ECS', 'Q_ECS_aller', 'Q_ECS_retour']].plot(ax=ax)
        #ax.set_title('Puissances échangeur ECS')
        #ax.set_ylabel('Puissance [W]')
        #ax.legend()
        #fig.tight_layout()
        #fig.canvas.manager.set_window_title('Puissances échangeur ECS')

        # 6. Stockage ECS (conservé identique)
        #fig_stock, (ax1, ax2) = plt.subplots(2, 1, figsize=(16, 9), sharex=True)
        #sorties.iloc[slice_][['T_ECS_1', 'T_ECS_n', 'T_ballon_out']].plot(
            #ax=ax1, 
            #color=['r', 'g', 'b'],
            #title='Températures ballon')
        #entrees.iloc[slice_][['m_ECS_stock (in)', 'm_ECS_dir (in)']].plot(
            #ax=ax2,
            #color=['m', 'c'],
            #title='Débits stockage')
        
        #fig_stock.canvas.manager.set_window_title('Stockage ECS')
        #fig_stock.tight_layout()

        plt.show()

if __name__ == '__main__':
    entrees = {}
    sorties = {}
    erreurs = {}
    piloter()   
    posttraiter(True)
    # Nettoyage si besoin
    
## tentative de calage de modele (pilotage temperature loi d'eau, débit fixe)
# recherche du débit qui minimise l'erreur annuelle

# def fun(m):
#     m = m[0]
#     global entrees, sorties, erreurs
#     entrees = {}
#     sorties = {}
#     erreurs = {}
#     PilotageLoiDEauTemperature.m_ch_ref = m
#     piloter()   
#     posttraiter(plot=False)

#     print(PilotageLoiDEauTemperature.m_ch_ref)
#     erreur1 = erreurs.loc[:,'erreur1'].mean()
#     return erreur1


# from scipy.optimize import minimize
# res = minimize(fun, [0.12], bounds=[(0.1, 1)], method='Powell')
# print(res)



## tentative de calage de modele (pilotage temperature loi d'eau, débit fixe)
# connaissant une puissance et la température de l'eau correspondante, on cherche le débit à faire circuler pour satisfaire cette puissance
# fait intervenir le DT_lm et une recherche de zero/minimum

# idx = 350000
# T_ch_in = PilotageLoiDEauTemperature.T_ch_in_loi_deau[idx]
# T_air = PilotageLoiDEauTemperature.T_air
# Cp = 4180
# S = getP_Radiateurs_S()
# Kg = getP_Radiateurs_U()
# P_ = P_ch[idx]
# print(P_, T_ch_in)
# def fun(m):
#     T_ch_out = max(T_ch_in - P_ /(m*Cp), T_air+0.1)
#     return (P_ - S * Kg * ((T_ch_in-T_air)-(T_ch_out-T_air)) / np.log((T_ch_in-T_air)/(T_ch_out-T_air)))**2

# from scipy.optimize import minimize
# res = minimize(fun, 0.3, bounds=[(0, None)])
# print(res)




















####
#  brouillon: ne pas utiliser
###
# figure: erreur (signée) en fonction de la température extérieure
# attention: étendue y modifiée
# l1 = f"P_chauffage_ref (coef=1)"
# P_ch = "P_chauffage"
# sr=((sorties[l1]-sorties[P_ch])/(sorties[l1]+1))
# sr = np.sign(sr) * (sr**2)
# sr = pd.Series(sr, index=index_, name="erreur (signe)").sort_index()
# T_ext_=pd.Series(T_ext, index=index_, name="T_ext").sort_index()
# df = pd.concat([sorties, erreurs, T_ext_, sr], axis=1)
# df.plot.scatter(x="T_ext", y="erreur (signe)", ylim=(-2,2), s=1, title='reference-observe')
