"""Curate format metadata only. No actual account examples/values are stored."""
import json,pathlib,re,collections
root=pathlib.Path('public/data');m=json.loads((root/'manifest.json').read_text());cc=set(m['countries'])|{'AE'}
reg=json.loads(pathlib.Path('evidence/sources/registry-formats.json').read_text())
# Names from audited rc.1, plus documented territory operating arrangements.
names={c:v['name'] for c,v in json.loads(pathlib.Path('evidence/sources/bank-coverage.json').read_text()).items()}
names.update(IO='Community Bank (Diego Garcia)',PN='Government Treasurer (banking service; not a bank)',HM='No local bank (uninhabited)',GS='No local bank documented',CL='BancoEstado (non-CuentaRUT test)',JE='NatWest International')
data={}
registry='https://www.swift.com/swift-resource/9606/download'
nordea='https://www.nordea.com/en/doc/payment-guide-v3.3.pdf'
def add(c,g,src,kind='Documented example',sep='',note=''):
 data[c]={'name':names.get(c,'No local bank documented'),'groups':g,'separator':sep,'coverage':kind,'source':src,'note':note}
for c,v in reg.items():
 if c not in cc:continue
 total=sum(v['groups'])
 if total==v['bban']-v['bank']-v['branch']:
  add(c,v['groups'],registry+'#page='+str(v['page']),sep=' ' if len(v['groups'])>1 else '',note='Domestic example; institution/branch identifier excluded. Representative format, not universal bank-specific format.')
# Explicit account-only components; no bank or branch component.
components={'FR':(11,34),'IT':(12,48),'FI':(11,31),'LV':(13,57),'PL':(16,72),'PT':(11,74),'RO':(16,76),'RU':(20,78),'NO':(7,69),'SE':(7,82),'SI':(10,83),'MK':(12,62),'RS':(15,77),'CZ':(16,23),'SK':(16,84),'SM':(12,85),'TR':(16,91)}
for c,(n,page) in components.items():
 if c in ['RU','SE']:continue # source account example/structure ambiguous; do not assert unsupported length
 add(c,[n],registry+'#page='+str(page),'Documented account component',note='Account-only component; other identifiers omitted. No grouping claimed for electronic form.')
# Prefix/account split from the registry for Czech and Slovak domestic examples; use fixed padded component widths and hyphen.
for c,page in [('CZ',23),('SK',84)]:add(c,[6,10],registry+'#page='+str(page),'Documented account component','-','Account prefix + account component, padded; bank identifier omitted.')
# France has account component 11, not full domestic grouped bank+branch.
# Relevant territorial extensions are named in the registry.
for c,parent in {'GF':'FR','GP':'FR','MQ':'FR','RE':'FR','PF':'FR','YT':'FR','NC':'FR','PM':'FR','WF':'FR','GG':'GB','IM':'GB','JE':'GB'}.items():
 p=data[parent];add(c,p['groups'],p['source'],'Documented shared format',p['separator'],'Registry explicitly includes territory in '+parent+' domestic system.')
# Selected bank-specific examples, primary or documented provider source.
specific={
'US':([10],'','https://www.wellsfargo.com/checking/','Documented range example','Wells Fargo states 9–13 digits; 10 is a representative length, no claim universal grouping.'),
'CA':([7],'','https://www.rbcroyalbank.com/rbcexpress/rbc-express-sps-import-export.pdf','Documented bank format','RBC account component seven digits, excludes branch/institution.'),
'AU':([8],'','https://www.commbank.com.au/support.digital-banking.confirm-account-number-digits.html','Documented bank format','CommBank standard account component eight digits.'),
'SG':([3,1,6],'-','https://www.dbs.com.sg/personal/support/bank-general-bank-branch-names-codes.html','Documented bank format','DBS 10 digits shown as 3-1-6. Mask only, no separate branch value.'),
'NZ':([7,3],'-','https://wise.com/au/blog/bsb-code-meaning-australia','Documented account component','Seven account digits plus three suffix digits; bank/branch excluded.'),
'JP':([7],'',nordea,'Documented example','Japan typical 7-digit account component; bank/branch excluded.'),
'LK':([10],'','https://www.lankapay.net/en/for-you/real-time-payments-cefts','Documented bank format','Bank of Ceylon ten account digits without branch.'),
'MY':([12],'','https://www.uob.com.my/infinity/pdf/ibg-duitnow-participating-bank.pdf','Documented bank format','Maybank 12-digit account.'),
'CO':([11],'','https://docs.wise.com/guides/product/send-money/use-cases/correspondent-swift-pacs-examples','Documented bank format','Bancolombia exact 11 digits.'),
'AR':([13],'','https://www.airwallex.com/docs/payouts/payout-network/bank-accounts/argentina','Documented account component','13 account digits only; bank and branch identifier excluded.'),
'PH':([10],'','https://wise.com/help/articles/5ZVX5ExdqoYlN1JXB8Gqsg/entering-php-bank-details','Documented range example','7–12 digits; representative 10, bank-specific format unverified.'),
'TH':([10],'','https://wise.com/help/articles/6vDfEiS63QkncPhlPJyacu/entering-thb-bank-details','Documented range example','5–16 digits; representative 10; bank-specific grouping unverified.'),
'KE':([12],'','https://wise.com/help/articles/2932362/guide-to-kes-transfers','Documented range example','8–20 digits; representative 12; bank-specific format unverified.'),
'ZA':([10],'','https://wise.com/help/articles/2932359/guide-to-zar-transfers','Documented range example','7–11 digits; representative 10.'),
'VN':([8],'','https://www.airwallex.com/docs/payouts/beneficiaries/verify-a-beneficiary-account/viet-nam','Documented example','Provider describes an 8-digit test-compatible account field; other banks vary.'),
'AM':([12],'',nordea,'Documented range example','11–16 domestic digits; sample 12, exact bank format unverified.'),
'BD':([13],'','https://wise.com/help/articles/2932161/guide-to-bdt-transfers','Documented range example','Up to 17 digits; reference 13 is not validated for Sonali Bank.'),
'HK':([8],'',nordea,'Documented range example','6–9 digits; representative 8; HSBC-specific grouping unverified.'),
'PE':([20],'','https://developer.payments.jpmorgan.com/docs/fraud-solutions/validation-services/capabilities/account-validation/account-validation-countries','Documented example','Provider lists 20-digit account field; not a claim of BCP domestic-only formatting.'),
'IN':([9],'',nordea,'Documented account component','Guide describes nine account digits; SBI-specific length not verified.'),
'MX':([11],'','https://www.airwallex.com/docs/payouts/payout-network/bank-accounts/mexico','Reference format','Account component reference only; bank-specific length unverified.'),
'ID':([13],'','https://metacpan.org/release/PERLANCAR/Sah-SchemaBundle-Business-ID-Mandiri-0.002/view/lib/Sah/SchemaBundle/Business/ID/Mandiri.pm','Reference format','Third-party 13-digit Mandiri rule; primary bank source unverified.'),
'SE':([7],'',registry+'#page=82','Reference format','Variable bank account layouts; source example combines identifiers, account-only format unverified.'),
'RU':([20],'',registry+'#page=78','Documented example','Registry domestic example 20 digits; display ungrouped account-only example; exact institution grouping unverified.'),
'IO':([10],'','https://www.dodcommunitybank.com/home/locations/diego_garcia','Reference format','Operating bank documented; length is illustrative US-style reference, not confirmed for Community Bank.'),
'HM':([8],'','https://www.antarctica.gov.au/antarctic-operations/stations-and-field-locations/heard-island/','Reference format','Uninhabited Australian territory, no local bank. AU representative mask only.'),
'GS':([8],'','https://gov.gs/wp-content/uploads/2026/01/Visiting-South-Georgia-25-26-FINAL.pdf','Reference format','No permanent population; cashless territory; no account standard verified; UK-style reference only.'),
'PN':([7,3],'-','https://digitallibrary.un.org/record/4102971/files/A_AC.109_2026_12-EN.pdf','Reference format','UN reports no banks; treasurer facilitates banking; name of servicing NZ bank not verified. NZ-style reference only.')
}
for c,(g,sep,src,kind,note) in specific.items():add(c,g,src,kind,sep,note)
# Additional public primary-source account-only layouts found in the rc.2 review.
add('UY',[14],'https://www.asistencia.brou.com.uy/preguntas/categoria/cambio-de-sistema','Documented bank format',note='BROU states 14 digits, without spaces or hyphens, composed of customer and subaccount components.')
add('DZ',[10],'https://www.bank-of-algeria.dz/stoodroa/2021/03/instruction6294-1.pdf','Documented account component',note='Bank of Algeria specifies the individual account component has 10 characters.')
add('MA',[16],'https://secure.ssa.gov/apps10/POMS.NSF/lnx/0202402297','Documented account component',note='16-digit account component; excludes institution and check key.')
add('SE',[7],'https://www.swedbank.se/en/private/cards-and-payment/internet-bank-payment-service.html','Documented bank format',note='Swedbank example with four-digit clearing identifier and 11 combined digits; seven account digits alone.')
add('CN',[19],'https://secure.ssa.gov/poms.nsf/links/0202402372','Documented example',note='Public transfer guide describes 19-digit account field; Bank of China-specific length and grouping are not verified.')
add('KR',[6,2,6],'https://fxkrw.com/pages/western-union-vs-wise-korea.php','Documented example','-','Secondary provider guide describes typical KB Kookmin grouping; primary bank confirmation NOT VERIFIED.')
# Related territories with a shared country bank environment: explicitly not verified bank-specific.
for c,parent in {'AX':'FI','SJ':'NO','CC':'AU','CX':'AU','NF':'AU','AS':'US','GU':'US','MP':'US','PR':'US','VI':'US','NU':'NZ'}.items():
 if c not in data:
  p=data[parent];add(c,p['groups'],p['source'],'Reference format',p['separator'],'Parent/regional banking reference; local bank exact length not independently verified.')
for c in sorted(cc):
 if c not in data:add(c,[10],'','Reference format',note='No documented account-only length/grouping established; ten-character synthetic UI fixture, NOT a real local account format.')
# Exact list for all source-country codes, including AE.
data={c:data[c] for c in sorted(cc)}
pathlib.Path('src/bank-formats.json').write_text(json.dumps({c:{k:v[k] for k in ('name','groups','separator','coverage')} for c,v in data.items()},ensure_ascii=False,separators=(',',':')))
pathlib.Path('evidence/sources/bank-coverage.json').write_text(json.dumps(data,ensure_ascii=False,indent=2))
print(collections.Counter(v['coverage'] for v in data.values()))
