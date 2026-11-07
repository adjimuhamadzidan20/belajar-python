def periksa_status_driver(jaket_dipakai, aplikasi_nyala, pakai_helm):
    if jaket_dipakai and aplikasi_nyala and pakai_helm:
        print('Driver siap dan aktif, siap jemput!')
    elif jaket_dipakai and pakai_helm:
        print('Driver siap namun belum menyalakan aplikasi')
    elif aplikasi_nyala:
        print('Driver belum siap namun sudah menyalakan aplikasi')
    else:
        print('Driver belum siap semuanya, tidak bisa jemput!')

periksa_status_driver(False, False, False)