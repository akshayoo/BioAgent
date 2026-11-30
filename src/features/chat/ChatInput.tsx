
import { Laptop, Folder, Plus, ArrowUp } from "lucide-react";
import styles from "./ChatInput.module.css";

function ChatInput() {
    return (
        <div className={styles.container}>
            <div className={styles.contextBar}>
                <button className={styles.activeContext}>
                    <Laptop size={15} />
                    This computer
                </button>

                <button className={styles.contextButton}>
                    <Folder size={15} />
                    Choose project
                </button>
            </div>

            <div className={styles.composer}>
                <textarea
                    placeholder="Ask BioAgent to analyse your data..."
                    rows={2}
                />

                <div className={styles.actions}>
                    <button className={styles.attachButton}>
                        <Plus size={19} />
                    </button>

                    <button
                        className={styles.sendButton}
                        aria-label="Send message"
                        type="button"
                    >
                        <ArrowUp size={18} />
                    </button>
                </div>
            </div>
        </div>
    );
}

export default ChatInput;
