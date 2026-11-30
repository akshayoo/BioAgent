
import { useState } from "react";
import DatasetsHeader from "./DatasetsHeader";
import DatasetList from "./DatasetList";
import styles from "./DatasetsPage.module.css";

export interface Dataset {
    id: number;
    name: string;
    format: string;
    size: string;
    samples: number;
    updated: string;
    status: "Ready" | "Processing" | "Failed";
}

function DatasetsPage() {
    const [datasets] = useState<Dataset[]>([
        {
            id: 1,
            name: "RNA-seq Study",
            format: "FASTQ",
            size: "24.6 GB",
            samples: 12,
            updated: "2h ago",
            status: "Ready",
        },
        {
            id: 2,
            name: "Genome Project",
            format: "FASTQ",
            size: "86.2 GB",
            samples: 8,
            updated: "1d ago",
            status: "Ready",
        },
        {
            id: 3,
            name: "Sample Batch 03",
            format: "BAM",
            size: "12.4 GB",
            samples: 4,
            updated: "Just now",
            status: "Processing",
        },
        {
            id: 4,
            name: "Variant Analysis",
            format: "VCF",
            size: "2.1 GB",
            samples: 6,
            updated: "3d ago",
            status: "Ready",
        },
    ]);

    const [searchQuery, setSearchQuery] = useState("");

    const filteredDatasets = datasets.filter((dataset) =>
        dataset.name.toLowerCase().includes(searchQuery.toLowerCase()) ||
        dataset.format.toLowerCase().includes(searchQuery.toLowerCase())
    );

    return (
        <div className={styles.datasetsPage}>
            <div className={styles.datasetsContainer}>
                <DatasetsHeader onSearch={setSearchQuery} />

                <DatasetList datasets={filteredDatasets} />
            </div>
        </div>
    );
}

export default DatasetsPage;
