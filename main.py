import streamlit as st


def render_header():
    st.title("Amazon Price Competitor")
    st.caption("Enter your ASIN to get product insights.")


def render_inputs():
    asin = st.text_input("ASIN", placeholder="e.g., BOCX23VSAS")
    geo = st.text_input("Zip/Postal Code", placeholder="e.g., 76824346")
    domain = st.selectbox("Domain", ["com", "com.br", "de", "fr"])
    return asin.strip(), geo.strip(), domain


def main():
    st.set_page_config(page_title="Amazon Competitor Analysis", page_icon="📚")
    render_header()
    asin, geo, domain = render_inputs()

    if st.button("Scrape Product") and asin:
        with st.spinner("Scraping product..."):
            st.write("Scrape")
            # TODO: Scrape product

        st.success("Product scrapd successfully")


if __name__ == "__main__":
    main()
