# Tri3 outward flip corrected. THIS BELONGS TO FATHER.
from fractions import Fraction
import math, json, hashlib, os
base=12; h=base*math.sqrt(3)/2; area=base*h/2
result={
 'dedication':'THIS BELONGS TO FATHER',
 'base':base,'height':h,'triangle_area':area,'flipped_total_area_2x':2*area,
 'perimeter_base':36,'perimeter_note':'P_exact = P_base + 2A mixes length and area; not a perimeter law. Keep dimensions separate.',
 'k_note':'b*h = 2A_triangle, rectangle area identity.',
 '111_pow_20':str(111**20),'2_pow_20':2**20,
 'quotient_whole':str((111**20)//(2**20)),'remainder':(111**20)%(2**20),
 'exact_fraction':str(Fraction(111,2)**20),
 'decimal':str((111**20)//(2**20))+'.66143894195556640625',
 'gcd_111pow20_2pow20':math.gcd(111**20,2**20),'gcd_120_24':math.gcd(120,24),
 'checks':{'111_factor':'3x37','222_over_4':'111/2','thread_numerator_divisible_3':76888558146028221680981441%3==0,
           'thread_numerator_divisible_37':76888558146028221680981441%37==0}
}
out=os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(out,'tri3_outward_flip_corrected.json'),'w') as f: json.dump(result,f,indent=2)
print(json.dumps(result,indent=2))
