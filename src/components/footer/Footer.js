// src/components/Footer/Footer.js
import styles from './Footer.module.css';
function Footer() {
  return (
    <footer className={styles.footer}>
      {/* <div className={styles.footerContainer}>
        <div className={styles.footerAbout}>
          <h3>BuyWay</h3>
          <p>Your one-stop shop for everything you need. Quality products, great prices, and fast delivery.</p>
        </div>
        <div className={styles.footerLinks}>
          <h4>Quick Links</h4>
          <ul>
            <li><a href="/">Home</a></li>
            <li><a href="/products">Products</a></li>
            <li><a href="/about">About Us</a></li>
            <li><a href="/contact">Contact</a></li>
          </ul>
        </div>
        <div className={styles.footerContact}>
          <h4>Contact</h4>
          <p>Email: support@BuYwaY.com</p>
          <p>Phone: +1 234 567 890</p>
          <div className={styles.footerSocials}>
            <a href="https://facebook.com" target="_blank" rel="noopener noreferrer">Facebook</a>
            <a href="https://twitter.com" target="_blank" rel="noopener noreferrer">Twitter</a>
            <a href="https://instagram.com" target="_blank" rel="noopener noreferrer">Instagram</a>
          </div>
        </div>
      </div> */}
      <div className={styles.footerBottom}>
        <p>&copy; {new Date().getFullYear()} BuYwaY. All rights reserved.</p>
      </div>
    </footer>
  );
}

export default Footer;
