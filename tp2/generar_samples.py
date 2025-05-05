from random import choice, randint

def generate_text(target_length, dictionary, word_length, dispersion=0):
    palabras = {length: list(words) for length, words in dictionary.items()}
    caso = []
    current_length = 0
    
    while current_length < target_length:  
        # Calcular una longitud de palabra aleatoria basada en la longitud promedio y dispersión  
        adjusted_length = word_length + randint(-dispersion, dispersion)
        # Asegurarse de que la longitud de la palabra es válida  
        adjusted_length = max(1, adjusted_length)  # Prevenir valores negativos o cero  
        
        if adjusted_length in palabras and palabras[adjusted_length]:
            palabra = choice(palabras[adjusted_length]) # Elegir una palabra aleatoria 
            caso.append(palabra)
            current_length += len(palabra)

        if current_length > target_length:  
            caso = caso[:-1]  # Quitar la última palabra que excede la longitud  
            break  

    return ''.join(caso)