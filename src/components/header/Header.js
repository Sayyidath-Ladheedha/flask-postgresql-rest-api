
import styles from './Header.module.css';
import buywayLogo from '../../image/shopping-cart.png'; 
function Header() {
  return (
    <header className={styles.header}>
      <div className={styles.logoSection}>
        <img src={buywayLogo} alt="Logo" className={styles.logo} />
        <h2 className={styles.brand}>BuYwaY</h2>
      </div>

      <nav className={styles.nav}>
        <div  className={styles.navLink}>Home</div>
        <div  className={styles.navLink}>Products</div>
        <div className={styles.navLink}>Cart</div>
        <div  className={styles.navLink}>Contact</div>
        <div className={styles.navLink}>About Us</div>
      </nav>
    </header>
  );
}

export default Header;
