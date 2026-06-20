from dotenv import load_dotenv
import os
from langchain_core.prompts import PromptTemplate
from langchain_ollama import ChatOllama

load_dotenv()


def main():
    print(os.environ.get("key"))
    print("Hello from aws-ai-agent!")
    information = """
Cristiano Ronaldo dos Santos Aveiro[a] (born 5 February 1985), nicknamed CR7, is a Portuguese professional footballer who plays as a forward for and captains both Saudi Pro League club Al-Nassr and the Portugal national team. Widely regarded as one of the greatest players in history and the greatest Portuguese player ever, he has won numerous individual accolades throughout his career, including five Ballons D'or, a record three UEFA Men's Player of the Year Awards, and four European Golden Shoes. He was also named the world's best player five times by FIFA.[note 3]

Ronaldo is one of the most decorated players in the history of professional football, having won 35 trophies in his career, including five UEFA Champions Leagues, two UEFA Nations Leagues and the UEFA European Championship. He holds the records for most goals (140) and assists (42) in the Champions League, goals (14) and assists (8) in the European Championship, and most international appearances (229), men's international goals (143) and most international victories (139). He is the only player to have scored 100 goals with four different clubs and to finish as top scorer in four different domestic leagues. He has made over 1,300 professional career appearances, the most by an outfield player, and has scored over 970 official senior career goals for club and country, making him the top goalscorer of all time.
"""
    summary_template="""
                 given the {information} about a persion i want you to create :
               1. short summary
               2. 2 interesting fact about him or her
                        """
    summary_prompt_template = PromptTemplate( input_variables=["information"],template=summary_template)

    llm = ChatOllama(temperature=0,model="qwen2.5-coder:3b")
    chain = summary_prompt_template | llm # chain here is runnable so till this point no execution but execution plan is ready
    response =chain.invoke(input={"information":information})
    print(response.content)
    print(response.usage_metadata.get('total_tokens'))
if __name__ == "__main__":
    main()
