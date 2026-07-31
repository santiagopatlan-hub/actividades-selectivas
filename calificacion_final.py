parcial = float(input("calificacion parciales (0-100): "))
proyecto = float(input("calificacion proyecto (0-100): "))
examen = float(input("calificacion examen final (0-100): "))

if (parcial < 0 or parcial > 100) or (proyecto < 0 or proyecto > 100) or (examen < 0 or examen > 100):
    print("error: las calificaciones deben estar entre 0 y 100")
else:
    calificacion_final = (parcial * 0.4) + (proyecto * 0.3) + (examen * 0.3)
    print("Calificación final:", calificacion_final)