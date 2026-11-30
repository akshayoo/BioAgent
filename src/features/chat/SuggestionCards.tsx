
import {
    FileSearch,
    Dna,
    ChartNoAxesCombined,
    BookOpen
} from "lucide-react";

import styles from "./SuggestionCards.module.css";

const suggestions = [
    {
        title: "FASTQ analysis",
        description: "Quality control and sequencing data analysis",
        icon: FileSearch
    },
    {
        title: "RNA-seq analysis",
        description: "Differential expression and gene discovery",
        icon: Dna
    },
    {
        title: "Visualisation",
        description: "Generate scientific plots and figures",
        icon: ChartNoAxesCombined
    },
    {
        title: "Interpret results",
        description: "Understand biological findings",
        icon: BookOpen
    }
];

function SuggestionCards() {
    return (
        <section className={styles.suggestions}>
            {suggestions.map((suggestion) => {
                const Icon = suggestion.icon;

                return (
                    <button
                        type="button"
                        className={styles.suggestionCard}
                        key={suggestion.title}
                    >
                        <div className={styles.cardHeader}>
                            <div className={styles.cardIcon}>
                                <Icon size={17} strokeWidth={1.7} />
                            </div>

                            <h3>{suggestion.title}</h3>
                        </div>

                        <p>{suggestion.description}</p>
                    </button>
                );
            })}
        </section>
    );
}

export default SuggestionCards;
