def encontrar_sospechoso(transacciones_sospechosas, transacciones_del_sospechoso):
    transacciones_sospechosas = sorted(transacciones_sospechosas, key=lambda x: x[1])

    for transaccion_sospechosa in transacciones_sospechosas:
        transaccion_sospechosa_inicio = (
            transaccion_sospechosa[0] - transaccion_sospechosa[1]
        )
        transaccion_sospechosa_fin = (
            transaccion_sospechosa[0] + transaccion_sospechosa[1]
        )

        hay_relacion = False
        for transaccion_del_sospechoso in transacciones_del_sospechoso:
            if (
                transaccion_sospechosa_inicio <= transaccion_del_sospechoso
                and transaccion_del_sospechoso <= transaccion_sospechosa_fin
            ):
                print(
                    f"{transaccion_del_sospechoso} ocurró durante {transaccion_sospechosa}."
                )
                hay_relacion = True
                break

        if not hay_relacion:
            print(
                f"{transaccion_del_sospechoso} no ocurrió durante ninguna de las transacciones sospechosas. Ergo, no es la rata."
            )
            return False

    print(
        f"Todas las transacciones del sospechoso ocurrieron en períodos donde hubo una transacción sospechosa. Ergo, es la rata."
    )
    return True
