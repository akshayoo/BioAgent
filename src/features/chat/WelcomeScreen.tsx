
import { Dna } from "lucide-react";
import ChatInput from "./ChatInput";
import SuggestionCards from "./SuggestionCards";
import styles from "./WelcomeScreen.module.css";

function WelcomeScreen() {
    return (
        <section className={styles.welcomeScreen}>
            <div className={styles.heading}>
                <Dna size={38} strokeWidth={1.5} />
                <h1>What would you like to analyse?</h1>
            </div>
            <div className={styles.Body}>
                <SuggestionCards />
            </div>

            <div className={styles.composer}>
                <ChatInput />
            </div>
        </section>
    );
}

export default WelcomeScreen;
