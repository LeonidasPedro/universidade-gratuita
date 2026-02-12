import re
import json
import requests

url = 'https://eventos.unochapeco.edu.br/eventos/'

response = requests.get(url)
response.raise_for_status() 
content = response.text


start_match = re.search(r'var viewModel = {', content)
end_match = re.search(r'}(;)\s*</script>', content, re.DOTALL)

if start_match and end_match:
    start_index = start_match.end() - 1
    end_index = end_match.start() + 1

    js_object_string = content[start_index:end_index]
    json_string = re.sub(r'([{,]\s*)([a-zA-Z_][a-zA-Z0-9_]*)\s*:', r'\1"\2":', js_object_string)
    json_string = json_string.replace('null', 'null').replace('true', 'true').replace('false', 'false')


    try:
        data = json.loads(json_string)
        
        ug_egressos_events = [
            event for event in data.get('listaEventos', [])
            if event.get('categoria') == 'UG - Egressos'
        ]

        if ug_egressos_events:
            print("Possíveis vagas:")
            for event in ug_egressos_events:
                title = event.get('titulo')
                base_url = event.get('urlCliente')
                relative_url = event.get('url')
                full_link = f"{base_url}{relative_url}" if base_url and relative_url else "Sem link"
                print(f"Title: {title}\nLink: {full_link}\n")
        else:
            print("Não sobrou nada pro beta.")

    except json.JSONDecodeError as e:
        print(f"Toma gap: {e}")
        print(f"Toma gap: {json_string[max(0, e.pos-100):e.pos+100]}")
    except Exception as e:
        print(f"Toma gap: {e}")
else:
    print("Tomou gap")
