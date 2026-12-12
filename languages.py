"""Six-language labels for the study calculator. All percentages use the 0–100 scale."""
LANGS={'en':'English','zh':'简体中文','fr':'Français','es':'Español','ja':'日本語','ko':'한국어'}
_TERMS = """title|28-day in-hospital mortality|28 天内同次住院死亡风险|Mortalité hospitalière à 28 jours|Mortalidad hospitalaria a 28 días|28日以内の院内死亡リスク|28일 이내 병원 내 사망 위험
study|Sepsis-associated acute kidney injury|脓毒症相关急性肾损伤|Insuffisance rénale aiguë associée au sepsis|Lesión renal aguda asociada a sepsis|敗血症関連急性腎障害|패혈증 관련 급성 신손상
only|For research use only|仅供研究|Recherche uniquement|Solo para investigación|研究専用|연구 전용
notice|Risk estimates are for reference and should not directly guide diagnosis or treatment.|预测结果仅供参考，请勿直接用于临床诊疗决策。|Les estimations du risque sont fournies à titre indicatif et ne doivent pas guider directement le diagnostic ou le traitement.|Las estimaciones del riesgo son orientativas y no deben guiar directamente el diagnóstico ni el tratamiento.|予測結果は参考情報です。診断や治療の判断に直接使用しないでください。|예측 결과는 참고용입니다. 진단이나 치료 결정에 직접 사용하지 마세요.
privacy|Enter only the requested values, without names, medical record numbers or other identifiers.|只需填写所列指标，请勿输入姓名、病历号等身份信息。|Saisissez uniquement les valeurs demandées, sans nom, numéro de dossier ni autre identifiant.|Introduzca solo los valores solicitados, sin nombres, números de historia clínica ni otros identificadores.|氏名やカルテ番号などの個人識別情報は含めず、指定された項目のみ入力してください。|이름이나 의무기록번호 등 개인 식별 정보는 제외하고 요청된 값만 입력하세요.
detail|Eligibility, measurement windows and validation|适用人群、取值窗口与验证|Population, mesures et validation|Población, mediciones y validación|対象、測定期間と検証|대상, 측정 기간 및 검증
timing|Prediction starts at the later of SA-AKI confirmation and 24 h after ICU admission. Use the preceding 24 h.|预测从 SA-AKI 确认与入住 ICU 满 24 小时两者中较晚的时点开始。采集窗为此前 24 小时。|La prédiction commence à la plus tardive des deux dates suivantes, confirmation de la SA-AKI ou 24 h après admission en réanimation. Utiliser les 24 h précédentes.|La predicción comienza en el momento más tardío entre la confirmación de SA-AKI y las 24 h del ingreso en UCI. Use las 24 h previas.|SA-AKI確認時とICU入室24時間後のうち遅い方を予測時点とし、直前24時間を使用します。|SA-AKI 확인 시점과 ICU 입실 24시간 후 중 더 늦은 시점부터 예측합니다. 직전 24시간 자료를 사용하세요.
eligible|Study population: first hospital and ICU admission, age >18 years, not pregnant, no maintenance dialysis. Patients were alive in the ICU at prediction time. A new KDIGO AKI episode began at or within seven days after Sepsis-3 onset. Earlier AKI required documented recovery before a new episode.|研究人群为首次住院且首次入住 ICU、年龄大于 18 岁、非妊娠且未行维持性透析者。预测时须存活且仍在 ICU。按 Sepsis-3 判定脓毒症，同时或其后 7 天内新发 KDIGO 定义的 AKI。此前有 AKI 者须先有恢复记录，再新发 AKI。|Première hospitalisation et admission en réanimation, âge >18 ans, sans grossesse ni dialyse chronique. Patient vivant en réanimation au moment de la prédiction. Nouvel épisode KDIGO au début du sepsis (Sepsis-3) ou dans les sept jours, après récupération documentée si épisode antérieur.|Primer ingreso hospitalario y en UCI, edad >18 años, sin embarazo ni diálisis crónica. Paciente vivo en UCI al predecir. Nuevo episodio KDIGO al inicio de la sepsis (Sepsis-3) o en los siete días siguientes, tras recuperación documentada si hubo lesión previa.|初回入院・初回ICU入室、18歳超、妊娠・維持透析なし。予測時点で生存しICU在室中。Sepsis-3発症時または7日以内の新規KDIGO AKIが対象です。先行AKIでは回復を確認後に再発した場合のみ対象です。|첫 입원 및 ICU 입실, 18세 초과, 비임신, 유지 투석 제외. 예측 시 ICU에 생존해 있어야 합니다. Sepsis-3 발생 시점부터 7일 이내 새로 발생한 KDIGO AKI를 대상으로 하며, 이전 AKI가 있으면 회복 기록 후 재발한 경우만 포함합니다.
window|Use medians of vital signs and laboratory values recorded in the window and available by the prediction time. For early confirmation, use the first 24 h of the ICU stay. Death after discharge or during readmission is outside the outcome.|生命体征和化验取窗内测量且截至预测时已可用的数值的中位数。早期确诊者取 ICU 首 24 小时。结局仅计预测起点后 28 天内同次住院死亡，出院后及再入院时死亡不计入。|Utiliser les médianes des constantes et analyses disponibles dans cette fenêtre, les premières 24 h de réanimation si la confirmation est précoce. Seuls les décès pendant le même séjour sont comptés.|Use medianas de constantes y análisis disponibles en esa ventana, las primeras 24 h en UCI si se confirmó antes. Solo se cuentan muertes durante el mismo ingreso.|予測時点までに判明した期間内のバイタル・検査値の中央値を使用します。早期確認例はICU最初の24時間です。同一入院中の死亡のみが対象です。|예측 시점에 확인 가능한 해당 기간 활력징후 및 검사값의 중앙값을 사용합니다. 조기 진단 시 ICU 첫 24시간입니다. 동일 입원 중 사망만 해당합니다.
validation|Internal test · MIMIC-IV|内部测试 · MIMIC-IV|Test interne · MIMIC-IV|Prueba interna · MIMIC-IV|内部テスト · MIMIC-IV|내부 시험 · MIMIC-IV
external|Temporal external validation · CareVue|时间外部验证 · CareVue|Validation temporelle externe · CareVue|Validación externa temporal · CareVue|時間的外部検証 · CareVue|시간적 외부 검증 · CareVue
caution|Only one healthcare system was studied. Calibration differed over time. The model underestimated average mortality in CareVue. An individual estimate may be inaccurate.|两个队列来自同一医疗系统。校准表现随时期变化，模型在 CareVue 平均低估死亡风险。个体估计存在不确定性。|Un seul système de santé étudié. La calibration variait avec le temps. La mortalité moyenne était sous-estimée dans CareVue. Toute prédiction individuelle est incertaine.|Se estudió un solo sistema sanitario. La calibración varió en el tiempo. Se subestimó la mortalidad media en CareVue. Las estimaciones individuales son inciertas.|単一医療システムの検証です。時期により較正に差があり、CareVueでは平均死亡リスクを過小評価しました。個人の推定には不確実性があります。|단일 의료체계에서 검증했습니다. 시기에 따라 보정 성능이 다르며 CareVue에서 평균 위험을 과소평가했습니다. 개인별 추정에는 불확실성이 있습니다.
missingInfo|Blank measurements are flagged. Five iterative imputers were fitted to bootstrap samples from the development set (n = 3,088), initialized with each sample’s medians. No missingness flags enter the model. The five Extra Trees probabilities are averaged.|空缺值会逐项标记。开发集（3,088 人）经自助抽样后，分别用各样本的中位数初始化五套迭代插补器。缺失标记不作为模型输入。结果为五套 Extra Trees 模型预测概率的平均值。|Champs vides signalés. Cinq imputations itératives sur échantillons bootstrap du développement (n = 3 088), initialisées par leurs médianes. Les indicateurs de valeurs manquantes sont exclus. Moyenne des cinq probabilités Extra Trees.|Se indican los campos vacíos. Cinco imputaciones iterativas se ajustaron en remuestras bootstrap de desarrollo (n = 3088) con sus medianas iniciales. No se usan indicadores de ausencia. Se promedian cinco probabilidades de Extra Trees.|空欄を明示します。開発集団（3,088例）の再標本ごとに中央値で初期化し、5組の反復代入を学習しました。欠測フラグは予測に使用せず、5モデルの確率を平均します。|빈 항목을 표시합니다. 개발군(3,088명)의 부트스트랩 표본별 중앙값으로 초기화한 5개 반복 대치기를 사용합니다. 결측 표시는 모델에 입력하지 않으며 5개 예측 확률을 평균합니다.
gly|Glycemic indices and insulin use|血糖指标与胰岛素使用|Indices glycémiques et administration d’insuline|Índices glucémicos y uso de insulina|血糖指標とインスリン投与|혈당 지표 및 인슐린 투여
glucoseInfo|SHR uses the first eligible glucose of this hospital admission, even if before ICU entry. Use the most recent HbA1c sampled from 30 days before ICU admission through prediction and available by then. For GV use all valid glucose measurements at ≥3 distinct times in the 24 h window.|SHR 使用本次住院首次有效血糖，可早于入 ICU。HbA1c 取入 ICU 前 30 天至预测时点采样、预测时已有结果的最近一次合格值。GV 使用采集窗内至少 3 个不同时间点的全部有效血糖。|SHR utilise la première glycémie de l’hospitalisation, même avant la réanimation, et la dernière HbA1c disponible prélevée depuis 30 jours avant l’entrée en réanimation. GV utilise toutes les glycémies à ≥3 temps distincts sur 24 h.|SHR usa la primera glucosa del ingreso hospitalario, incluso antes de UCI, y la última HbA1c disponible tomada desde 30 días antes de UCI. GV usa todas las glucosas en ≥3 momentos distintos en 24 h.|SHRは今回の入院時の最初の血糖（ICU入室前も可）と、ICU入室30日前から予測時点までの直近の結果判明済みHbA1cを使用します。GVは24時間内の異なる3時点以上の全有効値から算出します。|SHR은 이번 입원 첫 혈당(ICU 이전 포함)과 ICU 입실 30일 전부터 예측 시점까지 확인된 가장 최근 HbA1c로 계산합니다. GV는 24시간 이내 서로 다른 3시점 이상 전체 혈당으로 계산합니다.
direct|Enter SHR and GV|直接输入 SHR 和 GV|Saisir SHR et GV|Introducir SHR y GV|SHR・GVを入力|SHR 및 GV 입력
compute|Calculate from measurements|从测量值计算|Calculer à partir des mesures|Calcular con mediciones|測定値から計算|측정값으로 계산
insulin|Insulin administration recorded in 24 h|24 小时内有胰岛素给药记录|Administration d’insuline documentée sur 24 h|Administración de insulina registrada en 24 h|24時間以内のインスリン投与記録|24시간 이내 인슐린 투여 기록
yes|Yes|有|Oui|Sí|あり|있음
no|No record|无记录|Aucune trace|Sin registro|記録なし|기록 없음
adm|Admission glucose|入院血糖|Glycémie initiale|Glucosa inicial|入院時血糖|입원 혈당
count|Distinct sample times|不同测量时间点数|Temps distincts|Tiempos distintos|測定時点数|서로 다른 측정 시점
gmean|24 h mean glucose|24 小时血糖均值|Glycémie moyenne|Media de glucosa|平均血糖|평균 혈당
gsd|Sample SD|血糖样本标准差|Écart-type corrigé|DE muestral|標本標準偏差|표본 표준편차
vitals|Vital signs|生命体征|Constantes vitales|Signos vitales|バイタルサイン|활력징후
gas|Blood gas analysis|血气分析|Gaz du sang|Gasometría|血液ガス分析|혈액가스 분석
renal|Renal chemistry|生化（肾功能）|Biochimie rénale|Bioquímica renal|生化学（腎機能）|생화학 검사(신장 기능)
electrolytes|Electrolytes and anion gap|电解质与阴离子间隙|Électrolytes et trou anionique|Electrolitos y brecha aniónica|電解質とアニオンギャップ|전해질 및 음이온차
cbc|Complete blood count|血常规|Numération sanguine|Hemograma|血算|일반혈액검사
coag|Coagulation tests|凝血功能|Bilan de coagulation|Pruebas de coagulación|凝固検査|혈액응고검사
chemNote|Use the bicarbonate and anion gap reported on the chemistry panel.|碳酸氢根和阴离子间隙取自生化报告。|Utiliser les bicarbonates et le trou anionique du bilan biochimique.|Utilice el bicarbonato y la brecha aniónica del perfil bioquímico.|重炭酸イオンとアニオンギャップは生化学検査の値を使用します。|중탄산염과 음이온차는 생화학 검사 결과를 사용합니다.
hgbNote|For hemoglobin, enter one median across all eligible CBC and blood gas results.|血红蛋白取血常规和血气中全部有效结果的中位数，只填一次。|Pour l’hémoglobine, saisir une seule médiane de toutes les valeurs admissibles de la numération et des gaz du sang.|Para la hemoglobina, introduzca una sola mediana de todos los resultados válidos del hemograma y la gasometría.|ヘモグロビンは血算と血液ガス分析の有効値をまとめ、中央値を1回だけ入力します。|혈색소는 일반혈액검사와 혈액가스 분석에서 얻은 유효한 값을 모두 모아 중앙값을 한 번만 입력합니다.
hr|Heart rate|心率|Fréquence cardiaque|Frecuencia cardíaca|心拍数|심박수
rr|Respiratory rate|呼吸频率|Fréquence respiratoire|Frecuencia respiratoria|呼吸数|호흡수
sbp|Systolic BP|收缩压|PA systolique|PA sistólica|収縮期血圧|수축기 혈압
dbp|Diastolic BP|舒张压|PA diastolique|PA diastólica|拡張期血圧|이완기 혈압
map|Mean arterial pressure|平均动脉压|PA moyenne|PA media|平均動脈圧|평균 동맥압
lactate|Lactate|乳酸|Lactate|Lactato|乳酸|젖산
hgb|Hemoglobin|血红蛋白|Hémoglobine|Hemoglobina|ヘモグロビン|혈색소
hco3|Bicarbonate|碳酸氢根|Bicarbonates|Bicarbonato|重炭酸イオン|중탄산염
platelets|Platelet count|血小板计数|Plaquettes|Plaquetas|血小板数|혈소판 수
anion_gap|Anion gap (AG)|阴离子间隙（AG）|Trou anionique|Brecha aniónica|アニオンギャップ|음이온차
bun|Blood urea nitrogen (BUN)|血尿素氮（BUN）|Azote uréique sanguin|Nitrógeno ureico en sangre|尿素窒素（BUN）|혈액요소질소(BUN)
creat|Creatinine|血肌酐|Créatinine|Creatinina|クレアチニン|크레아티닌
sodium|Sodium|血钠|Sodium|Sodio|ナトリウム|나트륨
potassium|Potassium|血钾|Potassium|Potasio|カリウム|칼륨
chloride|Chloride|血氯|Chlorure|Cloruro|クロール|염소
example|Load example|载入示例|Exemple|Ejemplo|例を入力|예시
reset|Clear|清空|Effacer|Borrar|クリア|초기화
synthetic|Simulated example loaded. Edits use your own values.|已载入模拟示例，编辑后按新值计算。|Exemple simulé et modifiable.|Ejemplo simulado editable.|模擬例を編集できます。|수정 가능한 모의 사례입니다.
run|Calculate probability|计算预测概率|Calculer la probabilité|Calcular probabilidad|確率を計算|확률 계산
result|Estimated probability|预测概率|Probabilité estimée|Probabilidad estimada|推定確率|추정 확률
filled|Inputs provided|已提供的变量|Valeurs saisies|Datos disponibles|入力済み|입력한 항목
note|Enter insulin status, SHR and GV. Other blanks are flagged and imputed. Provide at least one vital sign or laboratory value.|须填写胰岛素记录、SHR、GV，并至少提供一项生命体征或化验。其余空缺会标记并插补。|Insuline, SHR, GV et au moins une constante ou analyse sont requises. Les autres cases vides sont signalées et imputées.|Indique insulina, SHR, GV y al menos una constante o análisis. Se indican e imputan los demás campos vacíos.|インスリン記録、SHR、GV、バイタルまたは検査値を最低1項目入力。空欄は表示して補完します。|인슐린 기록, SHR, GV 및 최소 한 가지 활력징후나 검사값이 필요합니다. 나머지 결측은 표시 후 대치합니다.
invalid|Check missing or invalid inputs|请检查必填项、范围或单位|Vérifier les champs|Revise las entradas|必須項目・値を確認|필수 입력 및 값 확인
imputed|Imputed fields|已插补变量|Valeurs imputées|Datos imputados|補完項目|대치한 항목
outside|Outside the development range. Verify units. The estimate is less reliable.|超出开发集观测范围，请检查单位。估计的可靠性可能降低。|Hors plage de développement. Vérifier les unités. Fiabilité réduite.|Fuera del rango de desarrollo. Revise unidades. Menor fiabilidad.|開発範囲外です。単位を確認してください。信頼性が低下します。|개발 범위를 벗어났습니다. 단위를 확인하세요. 신뢰도가 낮아집니다.
download|Export result · CSV|导出结果 · CSV|Exporter · CSV|Exportar · CSV|CSVを保存|CSV 저장
waiting|The study model is temporarily unavailable. No risk estimate has been calculated.|研究模型暂未连接，当前无法生成风险估计。|Modèle temporairement indisponible. Aucun résultat calculé.|Modelo temporalmente no disponible. No se calculó el resultado.|モデルは一時的に利用できません。予測は実行されていません。|모델을 일시적으로 사용할 수 없어 결과를 계산하지 않았습니다.
median|24 h medians|24 小时中位数|Médianes sur 24 h|Medianas de 24 h|24時間の中央値|24시간 중앙값
range|Observed range in development|开发集观测范围|Plage observée|Rango observado|開発集団の範囲|개발군 관측 범위
change|Edited inputs. Calculate again for a new estimate.|输入已改变，请重新计算。|Valeurs modifiées. Recalculer.|Datos modificados. Vuelva a calcular.|変更後は再計算してください。|입력이 변경되었습니다. 다시 계산하세요."""
LABELS={c:{} for c in LANGS}
for _row in _TERMS.splitlines():
    _key,*_names=_row.split("|")
    assert len(_names)==len(LANGS), _key
    for _code,_word in zip(LANGS,_names):
        LABELS[_code][_key]=_word
for _v in LABELS.values():
    _v.update(ph="pH",rdw="RDW",mchc="MCHC",pt="PT",ptt="PTT",shr="SHR",gv="GV",hba="HbA1c")
