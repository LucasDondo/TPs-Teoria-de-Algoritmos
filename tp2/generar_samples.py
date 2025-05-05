from random import seed, choice, randint

SEED = 11001

def generate_text(target_length, dictionary, word_length, dispersion=0):  
    seed(SEED)
    caso = []
    current_length = 0
    
    while current_length < target_length:  
        # Calcular una longitud de palabra aleatoria basada en la longitud promedio y dispersión  
        adjusted_length = word_length + randint(-dispersion, dispersion)
        # Asegurarse de que la longitud de la palabra es válida  
        adjusted_length = max(1, adjusted_length)  # Prevenir valores negativos o cero  
        
        if adjusted_length in dictionary and dictionary[adjusted_length]:
            palabra = choice(list(dictionary[adjusted_length]))  # Elegir una palabra al azar  
            caso.append(palabra)
            current_length += len(palabra)

        # Verificar si superamos la longitud deseada  
        if current_length > target_length:  
            caso = caso[:-1]  # Quitar la última palabra que excede la longitud  
            break  

    # Unir las palabras en un solo texto  
    return ''.join(caso)