import pickle
import streamlit as st

new_df = pickle.load(open('movies.pkl', 'rb'))
similarity = pickle.load(open('similarity.pkl', 'rb'))

def recommend(movie):
    movie_index = new_df[new_df['title'] == movie].index[0]
    distances = similarity[movie_index]
    movies_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]

    names = []
    for i in movies_list:
        names.append(new_df.iloc[i[0]].title)
    return names

st.title('Movie Recommender')
selected = st.selectbox('Pick a movie', new_df['title'])

if st.button('Recommend'):
    for name in recommend(selected):
        st.write(name)