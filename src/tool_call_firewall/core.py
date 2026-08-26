import fnmatch

def evaluate(call, policy):
 tool=call.get('tool'); args=call.get('arguments',{})
 rules=policy.get('tools',{}).get(tool)
 if not rules: return {'decision':'DENY','reasons':['Tool is not allowlisted.']}
 reasons=[]; approval=False
 required=set(rules.get('required',[])); missing=sorted(required-set(args))
 if missing: reasons.append('Missing required arguments: '+', '.join(missing))
 unexpected=sorted(set(args)-set(rules.get('allowed_arguments',args.keys())))
 if unexpected: reasons.append('Unexpected arguments: '+', '.join(unexpected))
 for key,maxv in rules.get('max_numeric',{}).items():
  if key in args and isinstance(args[key],(int,float)) and args[key]>maxv: reasons.append(f'{key} exceeds maximum {maxv}.')
 for key,patterns in rules.get('deny_patterns',{}).items():
  if key in args and any(fnmatch.fnmatch(str(args[key]),p) for p in patterns): reasons.append(f'{key} matches a denied pattern.')
 for key,threshold in rules.get('approval_over',{}).items():
  if key in args and isinstance(args[key],(int,float)) and args[key]>threshold: approval=True
 if reasons: return {'decision':'DENY','reasons':reasons}
 if rules.get('always_require_approval') or approval: return {'decision':'REQUIRE_APPROVAL','reasons':['Policy requires human approval.']}
 return {'decision':'ALLOW','reasons':[]}
