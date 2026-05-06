import streamlit as st
import plotly.express as px

st.title("Hello, Bernard!")

st.write("Welcome to your Streamlit app. This is a simple example to get you started.")

if st.button("Click me"):
    st.balloons()


df = px.data.gapminder() # replace with pd.read_csv('your_data.csv') if you have your own dataset

country =st.selectbox("Select Country", df['country'].unique())
start_year, end_year = st.slider("Select Year", min_value=1950, max_value=2010, value=(1950,2010))

def show_life_expectancy(start_year, end_year, country='Canada'):
    
    filtered_df = df[(df['year']>=start_year) & (df['year']<=end_year) & (df['country']==country)]
    figure = px.line(filtered_df, x="year", y="lifeExp", title=f'Life expectancy in {country} ({start_year}-{end_year})')
    return figure

fig = show_life_expectancy(start_year, end_year, country)

st.plotly_chart(fig)

st.dataframe(df)