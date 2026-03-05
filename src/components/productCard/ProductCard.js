import styles from "./ProductCard.module.css";

function ProductCard(props) {
  const starWidth = (props.rating.rate / 5) * 100; // convert rating to %

  return (
    <>
   
    <div className={styles.content}>
    
      <div className={styles.card}>
        <img src={props.image} alt={props.title} className={styles.image} />

        <div className={styles.cardContent}>
          <h3 className={styles.title}>{props.title}</h3>
          <p className={styles.description}>
            {props.description.slice(0, 100)}...
          </p>

        
          <div className={styles.ratingBox}>
            <span className={styles.ratingNumber}>{props.rating.rate}</span>

            <div
              className={styles.stars}
              style={{ "--star-width": `${starWidth}%` }}
            >
              ★★★★★
            </div>

            <span className={styles.reviewCount}>
              ({props.rating.count})
            </span>
          </div>

          <p className={styles.price}>₹ {props.price}</p>
          <button className={styles.addBtn}>Add to Cart</button>
        </div>
      </div>
    </div>
    </>
  );
}

export default ProductCard;
