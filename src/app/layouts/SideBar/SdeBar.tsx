import { Search, HomeIcon, Terminal, Database } from "lucide-react";
import styles from "./SideBar.module.css";

function SideBar() {
    return (
        <div className={styles.sidebar}>
            <div className={styles.header}>
                <h2 className={styles.logo}>BioAgent</h2>
                <button className={styles.iconButton}>
                    <Search />
                </button>
            </div>

            <div className={styles.navigation}>
                <div>
                    <button className={styles.navButton}>
                        <HomeIcon /> Home
                    </button>
                </div>

                <div>
                    <button className={styles.navButton}>
                        <HomeIcon /> Home
                    </button>
                </div>

                <div>
                    <button className={styles.navButton}>
                        <Database /> Datasets
                    </button>
                </div>

                <div>
                    <button className={styles.navButton}>
                        <Terminal /> Terminal
                    </button>
                </div>

                <div>
                    <button className={styles.navButton}>
                        <HomeIcon /> Home
                    </button>
                </div>
            </div>

            <div className={styles.profile}>
                <div className={styles.avatar}>AK</div>

                <div className={styles.profileInfo}>
                    <div className={styles.profileName}>Akshay</div>
                    <div className={styles.profilePlan}>Premium plan</div>
                </div>
            </div>
        </div>
    );
}

export default SideBar;