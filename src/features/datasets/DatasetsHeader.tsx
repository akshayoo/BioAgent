
import { Search, Upload } from "lucide-react";
import styles from "./DatasetsHeader.module.css";

interface DatasetsHeaderProps {
    onSearch: (value: string) => void;
}

function DatasetsHeader({ onSearch }: DatasetsHeaderProps) {
    return (
        <header className={styles.header}>
            <h1 className={styles.title}>Datasets</h1>

            <div className={styles.headerActions}>
                <div className={styles.searchBox}>
                    <Search size={15} strokeWidth={1.7} />

                    <input
                        type="text"
                        placeholder="Search datasets"
                        aria-label="Search datasets"
                        onChange={(event) => onSearch(event.target.value)}
                    />
                </div>

                <button
                    type="button"
                    className={styles.importButton}
                    title="Import a dataset"
                >
                    <Upload size={15} />
                    <span>Import dataset</span>
                </button>
            </div>
        </header>
    );
}

export default DatasetsHeader;
