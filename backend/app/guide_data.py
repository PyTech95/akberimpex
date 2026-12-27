"""Longer texts for search: the guides on the visa and employer pages, and one page per trade.

A trade page has the same address in both languages (/ru/trades/welders,
/en/trades/welders) but not the same reader: the Russian page is written for
employers who look for staff from India, the English one for candidates in India
who look for work in Russia. That is why the two are not announced to search
engines as translations of each other.

The texts use the site's simple markup: a blank line between blocks, "## " for a
heading, "- " for list items.

Procedure and time limits were checked in December 2026 against
https://en-bbpartners.ru/storage/editor/Guideline_Employment_of_foreign_citizen_in_Russia_050226.pdf
and public guides. Migration rules change often: re-check the numbers before
each new hiring season, and keep the date in the texts up to date.
"""

GUIDES = {
    "visa": {
        "body_en": (
            "## Russia work permit and work visa: what is the difference?\n\n"
            "An Indian citizen normally needs both. The work permit is the right to work in a certain region and "
            "occupation, and it is arranged through the employer in Russia. The work visa is the entry document in your "
            "passport, and you apply for it in India with the official invitation. A tourist visa or an e-visa does not "
            "give the right to work.\n\n"
            "## Russia work visa processing time\n\n"
            "The visa itself is only the last part. The employer's paperwork comes first, so plan for about 3 to 6 months "
            "in total under the general procedure. Typical time limits, checked in December 2026:\n\n"
            "- the vacancy is posted on the state job portal: at least 30 days;\n"
            "- the employer's permit to hire foreign staff: up to 30 days;\n"
            "- the work permit: up to 15 working days;\n"
            "- the invitation for the work visa: about 14 to 21 working days;\n"
            "- the visa at the consulate or visa centre: from several days to about four weeks.\n\n"
            "Most occupations also need a place in the yearly quota for foreign workers, which the employer requests in "
            "advance. If the employer already has a quota place and a permit, the wait is shorter.\n\n"
            "## How to apply for a Russia work visa from India\n\n"
            "You cannot start with the visa. Start with the job:\n\n"
            "- choose a vacancy and send your resume;\n"
            "- pass the interview and, for skilled trades, a practical test;\n"
            "- read and sign the job offer or contract;\n"
            "- wait while the employer arranges the permits and the invitation;\n"
            "- fill in the visa application form online, then submit your passport and papers at the visa centre or "
            "consulate for your region.\n\n"
            "The form is completed online, but the passport is submitted on paper, so a work visa that is \"fully "
            "online\" does not exist.\n\n"
            "## Documents for the visa application\n\n"
            "- passport with enough validity and blank pages;\n"
            "- the original or electronic invitation;\n"
            "- completed application form and photo;\n"
            "- HIV test certificate;\n"
            "- job offer or contract;\n"
            "- education and trade certificates, with a translation if it is requested.\n\n"
            "The consulate can ask for more, so confirm the current list before you apply.\n\n"
            "## After you arrive in Russia\n\n"
            "- migration registration: within 7 working days, arranged by the host or employer;\n"
            "- medical examination and fingerprinting: within 30 days;\n"
            "- extension: the first work visa is usually issued for up to 90 days and is then extended in Russia for the "
            "period of the work permit, up to one year.\n\n"
            "## What a work permit agency in India or Russia does\n\n"
            "An agency introduces you to an employer, prepares you for the interview and helps to collect the papers. It "
            "does not issue permits or visas: only the Russian authorities do. Before you sign or pay anything, ask any "
            "agency for the name of the employer, the job, the salary, the city and the contract in a language you "
            "understand. Do not sign a paper you cannot read."
        ),
        "body_ru": (
            "## Виза для работника из Индии: что оформляет работодатель\n\n"
            "Граждане Индии въезжают в Россию по визе, поэтому патент им не подходит. В общем порядке нужны разрешение на "
            "привлечение иностранных работников у компании, разрешение на работу у специалиста и приглашение, по которому "
            "он получает рабочую визу. Туристическая и электронная виза права на работу не дают.\n\n"
            "## Квота на работников из Индии\n\n"
            "Для большинства профессий нужна квота. Потребность в работниках компания заявляет заранее, как правило в "
            "первой половине года, предшествующего найму. Квота выдаётся на календарный год и не переносится. Без квоты "
            "можно пригласить специалистов по профессиям из перечня Минтруда и высококвалифицированных специалистов.\n\n"
            "## Сколько времени занимает оформление\n\n"
            "Ориентир по общему порядку: от 3 до 6 месяцев. Сроки отдельных этапов, проверено в декабре 2026 года:\n\n"
            "- размещение вакансии на портале «Работа России»: не менее 30 дней;\n"
            "- разрешение на привлечение иностранных работников: до 30 дней;\n"
            "- разрешение на работу: до 15 рабочих дней;\n"
            "- приглашение на въезд: примерно 14–21 рабочий день;\n"
            "- рабочая виза в консульстве или визовом центре: от нескольких дней до четырёх недель.\n\n"
            "## После приезда\n\n"
            "- постановка на миграционный учёт: в течение 7 рабочих дней;\n"
            "- медицинское освидетельствование и дактилоскопия: в течение 30 дней;\n"
            "- уведомление МВД о заключении трудового договора: в течение 3 рабочих дней;\n"
            "- продление визы: первая рабочая виза обычно выдаётся на срок до 90 дней, затем её продлевают на срок "
            "разрешения на работу, до одного года.\n\n"
            "Правила меняются, поэтому перед началом оформления мы уточняем действующий порядок для вашего региона и "
            "профессии."
        ),
        "faqs": [
            {
                "q_en": "How long does it take to get a Russia work visa for Indians?",
                "a_en": "Plan for about 3 to 6 months in total under the general procedure, because the employer's permits and the invitation come before the visa. The visa stage alone takes from several days to about four weeks.",
                "q_ru": "Сколько времени занимает рабочая виза для гражданина Индии?",
                "a_ru": "В общем порядке весь процесс занимает примерно от 3 до 6 месяцев: сначала разрешения и приглашение, затем виза. Сам визовый этап длится от нескольких дней до четырёх недель.",
            },
            {
                "q_en": "Can I apply for a Russia work visa online?",
                "a_en": "Only partly. The application form is filled in online, but the passport, invitation and other papers are submitted at a visa centre or consulate in India.",
                "q_ru": "Нужен ли патент работнику из Индии?",
                "a_ru": "Нет. Патент предназначен для граждан стран с безвизовым въездом. Работнику из Индии нужны разрешение на работу и рабочая виза.",
            },
            {
                "q_en": "Can I work in Russia on a tourist visa or an e-visa?",
                "a_en": "No. Work is allowed only with a work permit and a visa issued for work. Working on another type of visa can lead to a fine and removal from Russia.",
                "q_ru": "Можно ли нанять работника из Индии без квоты?",
                "a_ru": "Да, в двух основных случаях: профессия входит в перечень Минтруда, для которого квота не нужна, или специалиста оформляют как высококвалифицированного.",
            },
            {
                "q_en": "Do I need to speak Russian to work in Russia?",
                "a_en": "It depends on the job and on the permit. Many crews work with a coordinator or interpreter, but a certificate in Russian may be required for the permit. We tell you what applies to each vacancy.",
                "q_ru": "Как долго действует разрешение на работу?",
                "a_ru": "В общем порядке разрешение выдаётся на срок до одного года и действует в регионе и по профессии, которые в нём указаны.",
            },
        ],
    },
    "employers": {
        "body_ru": (
            "## Как нанять рабочих из Индии: порядок действий\n\n"
            "- Опишите задачу: профессия, число людей, регион, зарплата, график и проживание.\n"
            "- Проверьте, есть ли у компании квота и разрешение на привлечение иностранных работников.\n"
            "- Посмотрите анкеты и проведите онлайн-собеседования. Для рабочих профессий полезна проверка навыков.\n"
            "- Согласуйте условия и подготовьте трудовой договор.\n"
            "- Оформите разрешение на работу и приглашение, после чего специалист получает визу в Индии.\n"
            "- Встретьте работника, поставьте его на учёт и подайте уведомление в МВД.\n\n"
            "## Когда начинать подбор персонала из Индии\n\n"
            "Если квота и разрешение уже есть, начинайте за 3–4 месяца до выхода на работу. Если квоты нет, планируйте "
            "найм на следующий год: заявку на квоту подают заранее.\n\n"
            "## Что подготовить для заявки\n\n"
            "- должность и число работников;\n"
            "- требования к опыту и документам;\n"
            "- город, график, зарплата, питание и проживание;\n"
            "- желаемая дата выхода на работу."
        ),
        "body_en": (
            "## How to hire workers from India: the steps\n\n"
            "- Describe the task: trade, number of people, region, salary, schedule and accommodation.\n"
            "- Check whether your company has a quota place and a permit to hire foreign staff.\n"
            "- Review the profiles and hold online interviews. For manual trades a skills test helps.\n"
            "- Agree the terms and prepare the employment contract.\n"
            "- Arrange the work permit and the invitation; the specialist then gets the visa in India.\n"
            "- Meet the worker, complete the registration and notify the Ministry of Internal Affairs.\n\n"
            "## When to start\n\n"
            "With a quota place and a permit in hand, start 3 to 4 months before the first working day. Without a quota "
            "place, plan for the following year, because the quota is requested in advance."
        ),
        "faqs": [],
    },
}

TRADES = [
    {
        "slug": "welders",
        "name_ru": "Сварщики", "name_en": "Welders",
        "title_ru": "Сварщики из Индии для компаний России | AKBER IMPEX",
        "title_en": "Welder Jobs in Russia for Indians | AKBER IMPEX",
        "description_ru": "Подбор сварщиков из Индии: MIG/MAG, TIG, ручная дуговая сварка, металлоконструкции и трубы. Проверка навыков, собеседования, документы и рабочая виза.",
        "description_en": "Welder jobs in Russia for workers from India: MIG/MAG, TIG and arc welding. What employers check, which papers you need and how to apply with your resume.",
        "h1_ru": "Сварщики из Индии",
        "h1_en": "Welder jobs in Russia for Indians",
        "lead_ru": "Подбираем сварщиков из Индии для заводов, строительных и монтажных компаний России.",
        "lead_en": "How welders from India find work with Russian factories, construction and assembly companies.",
        "body_ru": (
            "## Каких сварщиков можно подобрать\n\n"
            "- полуавтоматическая сварка (MIG/MAG);\n"
            "- аргонодуговая сварка (TIG);\n"
            "- ручная дуговая сварка;\n"
            "- сварка металлоконструкций и трубопроводов;\n"
            "- газовая резка и подготовка кромок.\n\n"
            "## Как проверить сварщика до приезда\n\n"
            "Попросите видео пробного шва в нужном положении и на вашей толщине металла. На собеседовании уточните марки "
            "стали, диаметры труб и опыт чтения чертежей. Индийские свидетельства, например диплом ITI, подтверждают "
            "обучение, но для ответственных конструкций в России может понадобиться местная аттестация. Заложите на неё "
            "время после приезда.\n\n"
            "## Что указать в заявке\n\n"
            "- способ сварки, металл и толщины;\n"
            "- тип изделий и нужные допуски;\n"
            "- смена, вахта или постоянная работа;\n"
            "- кто выдаёт средства защиты и инструмент;\n"
            "- условия проживания и зарплата."
        ),
        "body_en": (
            "## What welding work is in demand\n\n"
            "- MIG/MAG welding of steel structures;\n"
            "- TIG welding of pipes and thin metal;\n"
            "- manual arc welding on construction sites;\n"
            "- gas cutting and edge preparation;\n"
            "- assembly from drawings as part of a crew.\n\n"
            "## What employers check\n\n"
            "Employers want to see real work, not only a certificate. Prepare a short video of a test weld, photos of "
            "finished work and a list of the processes, positions and thicknesses you know. An ITI certificate in the "
            "Welder trade and earlier overseas experience help. For critical structures you may have to pass a local "
            "qualification test in Russia.\n\n"
            "## How to write your welder resume\n\n"
            "- first line: welder, process and years of experience;\n"
            "- metals, thicknesses, pipe diameters and positions;\n"
            "- companies and projects with the years;\n"
            "- certificates and their expiry dates;\n"
            "- passport validity.\n\n"
            "## How to apply\n\n"
            "Look at the current vacancies first. If there is no welder vacancy today, send your resume with the form on "
            "this page. We contact you when an employer's request matches your experience. Applying does not guarantee a job."
        ),
    },
    {
        "slug": "tailors",
        "name_ru": "Швеи и портные", "name_en": "Tailors and sewing operators",
        "title_ru": "Швеи из Индии для швейных фабрик России | AKBER IMPEX",
        "title_en": "Tailor Jobs in Russia for Indians | AKBER IMPEX",
        "description_ru": "Подбор швей и портных из Индии для швейных производств: операторы промышленных машин, раскройщики, ОТК. Проверка навыков, документы и рабочая виза.",
        "description_en": "Tailor and sewing machine operator jobs in Russia for workers from India: skills employers test, how to prepare a resume, documents and how to apply.",
        "h1_ru": "Швеи и портные из Индии",
        "h1_en": "Tailor and sewing jobs in Russia for Indians",
        "lead_ru": "Подбираем швей, портных и раскройщиков из Индии для швейных производств России.",
        "lead_en": "How tailors and sewing machine operators from India find work at garment factories in Russia.",
        "body_ru": (
            "## Кого можно подобрать\n\n"
            "- операторы прямострочных машин и оверлока;\n"
            "- портные полного цикла;\n"
            "- раскройщики и помощники раскройщика;\n"
            "- контролёры качества;\n"
            "- утюжильщики и упаковщики.\n\n"
            "## Как проверить навыки\n\n"
            "Самый надёжный способ: видео с пробной операцией. Отправьте кандидату описание узла, например карман, "
            "воротник или молния, и попросите показать весь процесс. Так видны скорость, аккуратность и привычка к "
            "промышленной машине. На собеседовании спросите, с какими тканями и на каком потоке работал человек.\n\n"
            "## Что указать в заявке\n\n"
            "- ассортимент: спецодежда, трикотаж, верхняя одежда, домашний текстиль;\n"
            "- типы машин;\n"
            "- оклад или сдельная оплата и норма выработки;\n"
            "- график, проживание и питание;\n"
            "- число людей и дата выхода.\n\n"
            "Удобно нанимать группу с бригадиром, который говорит по-английски: он помогает передавать задания в первые недели."
        ),
        "body_en": (
            "## Typical jobs at a garment factory\n\n"
            "- lockstitch and overlock machine operator;\n"
            "- tailor who makes a full garment;\n"
            "- cutter and cutter's helper;\n"
            "- quality checker;\n"
            "- ironing and packing.\n\n"
            "## What employers check\n\n"
            "Most employers ask for a trial operation on video: a pocket, a collar or a zip. They look at speed, clean "
            "seams and confidence with an industrial machine. Say honestly which machines and fabrics you know. Some "
            "factories pay a fixed salary and others pay by the piece, so ask about the daily norm before you agree.\n\n"
            "## How to write your resume\n\n"
            "- first line: tailor or operator, and years of experience;\n"
            "- machines: lockstitch, overlock, flatlock, buttonhole;\n"
            "- garments and fabrics you have worked with;\n"
            "- factories and the years you worked there;\n"
            "- passport validity.\n\n"
            "## How to apply\n\n"
            "Check the current vacancies, or send your resume with the form on this page. We contact you when an "
            "employer's request matches your experience. Applying does not guarantee a job."
        ),
    },
    {
        "slug": "construction",
        "name_ru": "Строители", "name_en": "Construction workers",
        "title_ru": "Строители из Индии: рабочие на стройку | AKBER IMPEX",
        "title_en": "Construction Jobs in Russia for Indians | AKBER IMPEX",
        "description_ru": "Подбор строителей из Индии: каменщики, бетонщики, арматурщики, электромонтажники, отделочники. Бригады под заявку, собеседования, документы и виза.",
        "description_en": "Construction jobs in Russia for Indians: masons, steel fixers, carpenters, electricians, plasterers. Site conditions, documents and how to apply.",
        "h1_ru": "Строители из Индии",
        "h1_en": "Construction jobs in Russia for Indians",
        "lead_ru": "Подбираем строительных рабочих из Индии: отдельных специалистов и бригады под объект.",
        "lead_en": "How masons, steel fixers, electricians and other site workers from India find work in Russia.",
        "body_ru": (
            "## Каких рабочих можно подобрать на стройку\n\n"
            "- каменщики и штукатуры;\n"
            "- бетонщики, арматурщики и опалубщики;\n"
            "- электромонтажники и сантехники;\n"
            "- отделочники и плиточники;\n"
            "- разнорабочие.\n\n"
            "## Бригада или отдельные специалисты\n\n"
            "Для монолитных и отделочных работ удобнее бригада со своим старшим: люди уже знают друг друга, а задания "
            "передаёт один человек. Для узких работ, например электромонтажа, лучше отбирать каждого по навыкам.\n\n"
            "## Что учесть заранее\n\n"
            "- Климат: зимняя спецодежда и обогреваемые бытовки нужны с первого дня.\n"
            "- Безопасность: инструктаж должен быть понятен работнику, поэтому подготовьте перевод.\n"
            "- Регион: разрешение на работу действует в том регионе, для которого выдано. Это важно, если объекты в "
            "разных областях.\n"
            "- Срок: сопоставьте график стройки со сроками оформления документов.\n\n"
            "## Что указать в заявке\n\n"
            "Профессии и число людей, адрес объекта, график, зарплата, проживание, питание и дата начала работ."
        ),
        "body_en": (
            "## Trades on construction sites\n\n"
            "- mason, plasterer and tile fixer;\n"
            "- concrete worker, steel fixer and shuttering carpenter;\n"
            "- electrician and plumber;\n"
            "- painter and finisher;\n"
            "- helper.\n\n"
            "## What to know before you go\n\n"
            "Russian winters are cold and some work continues outdoors. Ask who provides winter clothing, tools and "
            "protective equipment. Ask how many hours and days a week you will work, where you will live and whether food "
            "is included. The work permit is valid for a certain region and occupation, so you cannot simply move to "
            "another city or job.\n\n"
            "## What employers check\n\n"
            "- years in the trade and types of buildings;\n"
            "- photos or videos of your work;\n"
            "- reading simple drawings;\n"
            "- readiness to work at height, if the job needs it;\n"
            "- health and a valid passport.\n\n"
            "## How to apply\n\n"
            "Check the current vacancies, or send your resume with the form on this page. Write your main trade in the "
            "first line. We contact you when an employer's request matches your experience. Applying does not guarantee a job."
        ),
    },
    {
        "slug": "warehouse",
        "name_ru": "Рабочие на склад", "name_en": "Warehouse workers",
        "title_ru": "Рабочие из Индии на склад: подбор персонала | AKBER IMPEX",
        "title_en": "Warehouse Jobs in Russia for Indians | AKBER IMPEX",
        "description_ru": "Рабочие из Индии на склад: комплектовщики, упаковщики, грузчики, водители погрузчика. Подбор под сезон и на постоянную работу, документы и рабочая виза.",
        "description_en": "Warehouse jobs in Russia for Indians: order pickers, packers, loaders, forklift operators. Duties, shifts, documents and how to apply with your resume.",
        "h1_ru": "Рабочие из Индии на склад",
        "h1_en": "Warehouse jobs in Russia for Indians",
        "lead_ru": "Подбираем складской персонал из Индии для логистических центров, торговли и производства.",
        "lead_en": "How order pickers, packers, loaders and forklift operators from India find work in Russia.",
        "body_ru": (
            "## Кого можно подобрать на склад\n\n"
            "- комплектовщики заказов;\n"
            "- упаковщики и маркировщики;\n"
            "- грузчики;\n"
            "- водители погрузчика и ричтрака;\n"
            "- кладовщики и приёмщики.\n\n"
            "## Как подготовить склад к новым работникам\n\n"
            "Адресное хранение и терминалы сбора данных снижают языковой барьер: работник идёт по номерам ячеек, а не по "
            "названиям. Переведите на английский короткую инструкцию и надписи по безопасности. Назначьте наставника на "
            "первые две недели.\n\n"
            "## Водители погрузчика\n\n"
            "Индийское удостоверение подтверждает опыт, но для работы на погрузчике в России нужны документы по местным "
            "правилам. Уточните это до найма и заложите время на оформление.\n\n"
            "## Что учесть по срокам\n\n"
            "Оформление занимает месяцы, поэтому персонал к осеннему сезону продаж планируют ещё весной. В заявке укажите "
            "число людей, смены, нормы, зарплату, проживание и расстояние до склада."
        ),
        "body_en": (
            "## Typical warehouse jobs\n\n"
            "- order picker with a handheld scanner;\n"
            "- packer and labeller;\n"
            "- loader;\n"
            "- forklift or reach truck operator;\n"
            "- storekeeper.\n\n"
            "## What the work is like\n\n"
            "Warehouses usually work in shifts, including nights. You walk a lot and lift boxes, and there is often a "
            "daily norm. Ask about the length of the shift, the norm, the days off and the distance from the "
            "accommodation to the warehouse.\n\n"
            "## What employers check\n\n"
            "- physical fitness and attention to detail;\n"
            "- basic English, so that you can read numbers and instructions;\n"
            "- experience with scanners or warehouse software, if you have it;\n"
            "- for forklift operators: a licence and years of practice. You may also need documents under Russian rules "
            "before you can drive.\n\n"
            "## How to apply\n\n"
            "Check the current vacancies, or send your resume with the form on this page. We contact you when an "
            "employer's request matches your experience. Applying does not guarantee a job."
        ),
    },
    {
        "slug": "factory",
        "name_ru": "Рабочие на производство", "name_en": "Factory workers",
        "title_ru": "Рабочие из Индии на производство и завод | AKBER IMPEX",
        "title_en": "Factory Jobs in Russia for Indians | AKBER IMPEX",
        "description_ru": "Рабочие из Индии на производство: операторы станков и линий, слесари, сборщики, упаковщики. Подбор под заявку завода, собеседования, документы и виза.",
        "description_en": "Factory jobs in Russia for Indians: machine and line operators, fitters, assemblers, packers. Duties, skills, documents and how to apply.",
        "h1_ru": "Рабочие из Индии на производство",
        "h1_en": "Factory jobs in Russia for Indians",
        "lead_ru": "Подбираем рабочих из Индии для заводов, цехов и пищевых производств России.",
        "lead_en": "How machine operators, fitters, assemblers and packers from India find work at plants in Russia.",
        "body_ru": (
            "## Кого можно подобрать на завод\n\n"
            "- операторы станков, в том числе с ЧПУ;\n"
            "- операторы производственных линий;\n"
            "- слесари и сборщики;\n"
            "- упаковщики;\n"
            "- подсобные рабочие.\n\n"
            "## Как отобрать рабочих под ваше оборудование\n\n"
            "Пришлите марку станка или фото линии: кандидат сразу скажет, работал ли он на похожем оборудовании. Для "
            "операторов ЧПУ уточните систему управления, материалы и точность. Для пищевого производства проверьте "
            "готовность соблюдать санитарные требования и оформить медицинскую книжку.\n\n"
            "## Первые недели на производстве\n\n"
            "- инструктаж по охране труда на понятном языке;\n"
            "- наставник в каждой смене;\n"
            "- короткие инструкции с фотографиями у рабочего места;\n"
            "- один контакт для бытовых вопросов.\n\n"
            "## Что указать в заявке\n\n"
            "Профессии, число людей, оборудование, график смен, зарплата, проживание, регион и дата выхода на работу."
        ),
        "body_en": (
            "## Typical factory jobs\n\n"
            "- machine operator, including CNC;\n"
            "- production line operator;\n"
            "- fitter and assembler;\n"
            "- packer;\n"
            "- production helper.\n\n"
            "## What employers check\n\n"
            "Operators should name the machines and control systems they know, for example Fanuc, and the materials and "
            "tolerances they worked with. An ITI trade or a technical diploma helps. For helpers and packers, good health, "
            "reliability and readiness for shift work matter most. Food plants also require medical checks.\n\n"
            "## Questions to ask before you agree\n\n"
            "- What exactly will I do, and on which machine?\n"
            "- How long is a shift, and are there night shifts?\n"
            "- What is the salary after tax, and when is it paid?\n"
            "- Who pays for accommodation, food and transport?\n"
            "- Which training is given at the start?\n\n"
            "## How to apply\n\n"
            "Check the current vacancies, or send your resume with the form on this page. We contact you when an "
            "employer's request matches your experience. Applying does not guarantee a job."
        ),
    },
]
TRADE_BY_SLUG = {trade["slug"]: trade for trade in TRADES}
