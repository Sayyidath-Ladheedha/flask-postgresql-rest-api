import ProductList from '../productCardList/ProductList';
// import styles from '../productCard/ProductCard.module.css';
function Home() {
   
    return (
        <div><h2 style={{textAlign:"center",marginTop:"20px",fontweight: "bold",color:" rgb(209, 132, 132)"}}>Shop, Click, Enjoy!</h2>
        <ProductList/>
        </div>

      
    );
}

export default Home;