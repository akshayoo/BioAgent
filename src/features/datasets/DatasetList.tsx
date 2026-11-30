
import {
    File,
    MoreHorizontal,
    ArrowDown,
} from "lucide-react";

import type { Dataset } from "./DatasetsPage";
import styles from "./DatasetList.module.css";

interface DatasetListProps {
    datasets: Dataset[];
}

function DatasetList({ datasets }: DatasetListProps) {
    return (
        <section className={styles.datasetList}>
            <div className={styles.tableHeader}>
                <span>Name</span>
                <span>Format</span>
                <span>Size</span>
                <span>Samples</span>

                <button type="button" className={styles.sortButton}>
                    Updated
                    <ArrowDown size={13} />
                </button>

                <span>Status</span>
                <span></span>
            </div>

            {datasets.length === 0 ? (
                <div className={styles.emptyState}>
                    No datasets found.
                </div>
            ) : (
                datasets.map((dataset) => (
                    <div className={styles.datasetRow} key={dataset.id}>
                        <div className={styles.datasetName}>
                            <File size={16} strokeWidth={1.7} />
                            <span title={dataset.name}>{dataset.name}</span>
                        </div>

                        <span className={styles.format}>
                            {dataset.format}
                        </span>

                        <span className={styles.size}>
                            {dataset.size}
                        </span>

                        <span className={styles.samples}>
                            {dataset.samples}
                        </span>

                        <span className={styles.updated}>
                            {dataset.updated}
                        </span>

                        <div className={styles.statusContainer}>
                            <span
                                className={`${styles.status} ${
                                    styles[dataset.status.toLowerCase()]
                                }`}
                            >
                                <span className={styles.statusDot}></span>
                                {dataset.status}
                            </span>
                        </div>

                        <button
                            type="button"
                            className={styles.moreButton}
                            aria-label={`More options for ${dataset.name}`}
                            title="More options"
                        >
                            <MoreHorizontal size={17} />
                        </button>
                    </div>
                ))
            )}
        </section>
    );
}

export default DatasetList;
