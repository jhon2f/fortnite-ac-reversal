# Devirtualized pseudocode — chain driver_140493550

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140493550` |
| seed | `0x319a3b0fc2f252e7` |
| insns_emulated | `4000` |
| expected_insns | `2467` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x7d08dd0546896f28` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2131 |
| raw mem_writes | 5414 |
| stmts after lifting | 4683 |
| constant-only writes before fold | 3002 |
| constant-only writes after fold  | 3002 |
| byte-stores coalesced | 248 |
| stmts killed by DCE | 2030 |
| CSE duplicate RHS avoided | 144 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 1.81 |

## Final register state (meta.final_regs)

```
   rax = 0x7d08dd05468963aa
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x7d08dd0546896f2a
```

## CSE common sub-expressions

```
    t1 = (v4904 >> 0x2)
    t2 = zext<?>(v4913)
    t3 = zext<?>(v4920)
    t4 = zext<?>(v4928)
    t5 = zext<?>(v4948)
    t6 = zext<?>(v4957)
    t7 = zext<?>(v4977)
    t8 = zext<?>(v4989)
    t9 = zext<?>(v4999)
   t10 = zext<?>(v5008)
   t11 = zext<?>(v5017)
   t12 = zext<?>(v5020)
   t13 = zext<?>(v5029)
   t14 = zext<?>(v5036)
   t15 = zext<?>(v5044)
   t16 = zext<?>(v5052)
   t17 = zext<?>(v5106)
   t18 = zext<?>(v5114)
   t19 = zext<?>(v5125)
   t20 = concat(0x0, (((~(v5142) & ~(v5146)) == 1) ? 0x1 : 0x0))
   t21 = concat(0x0, (((~(v5159) & ~(v5163)) == 1) ? 0x1 : 0x0))
   t22 = zext<?>(v5174)
   t23 = zext<?>(v5185)
   t24 = zext<?>(v5193)
   t25 = zext<?>(v5202)
   t26 = zext<?>(v5213)
   t27 = concat(0x0, ((v5239 == 1) ? 0x1 : 0x0))
   t28 = zext<?>(v5251)
   t29 = zext<?>(v5259)
   t30 = concat(0x0, (((~(v5277) & ~(v5281)) == 1) ? 0x1 : 0x0))
   t31 = zext<?>(v5292)
   t32 = zext<?>(v5295)
   t33 = zext<?>(v5306)
   t34 = zext<?>(v5315)
   t35 = zext<?>(v5326)
   t36 = zext<?>(v5334)
   t37 = zext<?>(v5351)
   t38 = zext<?>(v5359)
   t39 = zext<?>(v5399)
   t40 = zext<?>(v5426)
   t41 = concat(0x0, (((~(v5452) & ~(v5456)) == 1) ? 0x1 : 0x0))
   t42 = zext<?>(v5474)
   t43 = zext<?>(v5508)
   t44 = concat(0x0, ((v5495 == 1) ? 0x1 : 0x0))
   t45 = zext<?>(v5520)
   t46 = zext<?>(v5528)
   t47 = zext<?>(v5536)
   t48 = zext<?>(v5549)
   t49 = zext<?>(v5564)
   t50 = concat(0x0, ((v5585 == 1) ? 0x1 : 0x0))
   t51 = zext<?>(v5596)
   t52 = concat(0x0, ((v5615 == 1) ? 0x1 : 0x0))
   t53 = zext<?>(v5630)
   t54 = concat(0x0, (((~(v5647) & ~(v5651)) == 1) ? 0x1 : 0x0))
   t55 = zext<?>(v5655)
   t56 = zext<?>(v5665)
   t57 = zext<?>(v5668)
   t58 = zext<?>(v5677)
   t59 = concat(0x0, ((v5698 == 1) ? 0x1 : 0x0))
   t60 = zext<?>(v5702)
   t61 = zext<?>(v5705)
   t62 = zext<?>(v5713)
   t63 = zext<?>(v5721)
   t64 = zext<?>(v5732)
   t65 = zext<?>(v5740)
   t66 = zext<?>(v5749)
   t67 = zext<?>(v5758)
   t68 = concat(0x0, (((~(v5775) & ~(v5779)) == 1) ? 0x1 : 0x0))
   t69 = zext<?>(v5783)
   t70 = zext<?>(v5800)
   t71 = concat(extract<63:16>(v5803), (extract<15:0>(v5283) | extract<15:0>(v5259)))
   t72 = concat(0x0, ((v5810 == 1) ? 0x1 : 0x0))
   t73 = zext<?>(v5814)
   t74 = zext<?>(v5817)
   t75 = zext<?>(v5825)
   t76 = zext<?>(v5835)
   t77 = zext<?>(v5846)
   t78 = zext<?>(v5855)
   t79 = zext<?>(v5866)
   t80 = zext<?>(v5878)
   t81 = zext<?>(v5886)
   t82 = zext<?>(v5903)
   t83 = zext<?>(v5911)
   t84 = zext<?>(v5946)
   t85 = zext<?>(v5956)
   t86 = concat(0xfff, (((~(v5979) & ~(v5983)) == 1) ? 0x1 : 0x0))
   t87 = zext<?>(v5987)
   t88 = concat(extract<63:8>(v5988), (((v5495 == 1) ? 0x1 : 0x0) & v5471))
   t89 = zext<?>(v5997)
   t90 = concat(extract<63:8>(v5998), ((((~(v5452) & ~(v5456)) == 1) ? 0x1 : 0x0) | (((v5495 == 1) ? 0x1 : 0x0) & v5471)))
   t91 = zext<?>(v6007)
   t92 = concat(extract<63:8>(v5988), ((v6021 == 1) ? 0x1 : 0x0))
   t93 = concat(extract<63:8>(v5988), (((v6021 == 1) ? 0x1 : 0x0) & ((((~(v5452) & ~(v5456)) == 1) ? 0x1 : 0x0) | (((v5495 == 1) ? 0x1 : 0x0) & v5471))))
   t94 = concat(extract<63:8>(v5988), ((((v6021 == 1) ? 0x1 : 0x0) & ((((~(v5452) & ~(v5456)) == 1) ? 0x1 : 0x0) | (((v5495 == 1) ? 0x1 : 0x0) & v5471))) | (((~(v5979) & ~(v5983)) == 1) ? 0x1 : 0x0)))
   t95 = concat(extract<63:8>(v6008), ((v6043 == 1) ? 0x1 : 0x0))
   t96 = zext<?>(v6053)
   t97 = concat(extract<63:8>(v6054), (((v5585 == 1) ? 0x1 : 0x0) & v5505))
   t98 = zext<?>(v6063)
   t99 = concat(extract<63:8>(v6064), (((v5615 == 1) ? 0x1 : 0x0) | (((v5585 == 1) ? 0x1 : 0x0) & v5505)))
  t100 = concat(extract<63:8>(v6054), ((v6078 == 1) ? 0x1 : 0x0))
  t101 = concat(extract<63:8>(v6054), (((v6078 == 1) ? 0x1 : 0x0) & (((v5615 == 1) ? 0x1 : 0x0) | (((v5585 == 1) ? 0x1 : 0x0) & v5505))))
  t102 = concat(extract<63:8>(v6054), ((((v6078 == 1) ? 0x1 : 0x0) & (((v5615 == 1) ? 0x1 : 0x0) | (((v5585 == 1) ? 0x1 : 0x0) & v5505))) | ((v6043 == 1) ? 0x1 : 0x0)))
  t103 = concat(extract<63:8>(v5975), (((~(v6098) & ~(v6102)) == 1) ? 0x1 : 0x0))
  t104 = concat(0x0, (((v5698 == 1) ? 0x1 : 0x0) & v5171))
  t105 = zext<?>(v6113)
  t106 = concat(extract<63:8>(v6114), ((((~(v5647) & ~(v5651)) == 1) ? 0x1 : 0x0) | (((v5698 == 1) ? 0x1 : 0x0) & v5171)))
  t107 = zext<?>(v6123)
  t108 = zext<?>(v6132)
  t109 = concat(extract<63:8>(v6064), ((v6146 == 1) ? 0x1 : 0x0))
  t110 = concat(extract<63:8>(v6064), (((v6146 == 1) ? 0x1 : 0x0) & ((((~(v5647) & ~(v5651)) == 1) ? 0x1 : 0x0) | (((v5698 == 1) ? 0x1 : 0x0) & v5171))))
  t111 = concat(0x0, (((v5810 == 1) ? 0x1 : 0x0) & v5289))
  t112 = zext<?>(v6164)
  t113 = concat(extract<63:8>(v6165), ((((~(v5775) & ~(v5779)) == 1) ? 0x1 : 0x0) | (((v5810 == 1) ? 0x1 : 0x0) & v5289)))
  t114 = zext<?>(v6174)
  t115 = concat(extract<63:8>(v6064), ((((v6146 == 1) ? 0x1 : 0x0) & ((((~(v5647) & ~(v5651)) == 1) ? 0x1 : 0x0) | (((v5698 == 1) ? 0x1 : 0x0) & v5171))) | (((~(v6098) & ~(v6102)) == 1) ? 0x1 : 0x0)))
  t116 = zext<?>(v6189)
  t117 = zext<?>(v6197)
  t118 = concat(extract<63:8>(v6133), ((v6211 == 1) ? 0x1 : 0x0))
  t119 = concat(extract<63:8>(v6133), (((v6211 == 1) ? 0x1 : 0x0) & ((((~(v5775) & ~(v5779)) == 1) ? 0x1 : 0x0) | (((v5810 == 1) ? 0x1 : 0x0) & v5289))))
  t120 = concat(extract<63:8>(v5741), (((~(v6224) & ~(v6228)) == 1) ? 0x1 : 0x0))
  t121 = concat(extract<63:8>(v6190), (extract<7:0>(v6189) + v5972))
  t122 = concat(extract<63:8>(v5947), extract<7:0>(v5946))
  t123 = concat(extract<63:8>(v5741), ((((~(v6224) & ~(v6228)) == 1) ? 0x1 : 0x0) | (((v6211 == 1) ? 0x1 : 0x0) & ((((~(v5775) & ~(v5779)) == 1) ? 0x1 : 0x0) | (((v5810 == 1) ? 0x1 : 0x0) & v5289)))))
  t124 = concat(extract<63:8>(v6190), ((extract<7:0>(v6189) + v5972) + ((((v6146 == 1) ? 0x1 : 0x0) & ((((~(v5647) & ~(v5651)) == 1) ? 0x1 : 0x0) | (((v5698 == 1) ? 0x1 : 0x0) & v5171))) | (((~(v6098) & ~(v6102)) == 1) ? 0x1 : 0x0))))
  t125 = concat(extract<63:8>(v6190), (((extract<7:0>(v6189) + v5972) + ((((v6146 == 1) ? 0x1 : 0x0) & ((((~(v5647) & ~(v5651)) == 1) ? 0x1 : 0x0) | (((v5698 == 1) ? 0x1 : 0x0) & v5171))) | (((~(v6098) & ~(v6102)) == 1) ? 0x1 : 0x0))) + ((((~(v6224) & ~(v6228)) == 1) ? 0x1 : 0x0) | (((v6211 == 1) ? 0x1 : 0x0) & ((((~(v5775) & ~(v5779)) == 1) ? 0x1 : 0x0) | (((v5810 == 1) ? 0x1 : 0x0) & v5289))))))
  t126 = concat(extract<63:8>(v5947), (extract<7:0>(v5946) + ((((v6021 == 1) ? 0x1 : 0x0) & ((((~(v5452) & ~(v5456)) == 1) ? 0x1 : 0x0) | (((v5495 == 1) ? 0x1 : 0x0) & v5471))) | (((~(v5979) & ~(v5983)) == 1) ? 0x1 : 0x0))))
  t127 = concat(extract<63:8>(v5947), ((extract<7:0>(v5946) + ((((v6021 == 1) ? 0x1 : 0x0) & ((((~(v5452) & ~(v5456)) == 1) ? 0x1 : 0x0) | (((v5495 == 1) ? 0x1 : 0x0) & v5471))) | (((~(v5979) & ~(v5983)) == 1) ? 0x1 : 0x0))) + ((((v6078 == 1) ? 0x1 : 0x0) & (((v5615 == 1) ? 0x1 : 0x0) | (((v5585 == 1) ? 0x1 : 0x0) & v5505))) | ((v6043 == 1) ? 0x1 : 0x0))))
  t128 = concat(extract<63:8>(v5947), (((extract<7:0>(v5946) + ((((v6021 == 1) ? 0x1 : 0x0) & ((((~(v5452) & ~(v5456)) == 1) ? 0x1 : 0x0) | (((v5495 == 1) ? 0x1 : 0x0) & v5471))) | (((~(v5979) & ~(v5983)) == 1) ? 0x1 : 0x0))) + ((((v6078 == 1) ? 0x1 : 0x0) & (((v5615 == 1) ? 0x1 : 0x0) | (((v5585 == 1) ? 0x1 : 0x0) & v5505))) | ((v6043 == 1) ? 0x1 : 0x0))) - (((extract<7:0>(v6189) + v5972) + ((((v6146 == 1) ? 0x1 : 0x0) & ((((~(v5647) & ~(v5651)) == 1) ? 0x1 : 0x0) | (((v5698 == 1) ? 0x1 : 0x0) & v5171))) | (((~(v6098) & ~(v6102)) == 1) ? 0x1 : 0x0))) + ((((~(v6224) & ~(v6228)) == 1) ? 0x1 : 0x0) | (((v6211 == 1) ? 0x1 : 0x0) & ((((~(v5775) & ~(v5779)) == 1) ? 0x1 : 0x0) | (((v5810 == 1) ? 0x1 : 0x0) & v5289)))))))
  t129 = concat(extract<63:8>(v5947), ((((extract<7:0>(v5946) + ((((v6021 == 1) ? 0x1 : 0x0) & ((((~(v5452) & ~(v5456)) == 1) ? 0x1 : 0x0) | (((v5495 == 1) ? 0x1 : 0x0) & v5471))) | (((~(v5979) & ~(v5983)) == 1) ? 0x1 : 0x0))) + ((((v6078 == 1) ? 0x1 : 0x0) & (((v5615 == 1) ? 0x1 : 0x0) | (((v5585 == 1) ? 0x1 : 0x0) & v5505))) | ((v6043 == 1) ? 0x1 : 0x0))) - (((extract<7:0>(v6189) + v5972) + ((((v6146 == 1) ? 0x1 : 0x0) & ((((~(v5647) & ~(v5651)) == 1) ? 0x1 : 0x0) | (((v5698 == 1) ? 0x1 : 0x0) & v5171))) | (((~(v6098) & ~(v6102)) == 1) ? 0x1 : 0x0))) + ((((~(v6224) & ~(v6228)) == 1) ? 0x1 : 0x0) | (((v6211 == 1) ? 0x1 : 0x0) & ((((~(v5775) & ~(v5779)) == 1) ? 0x1 : 0x0) | (((v5810 == 1) ? 0x1 : 0x0) & v5289)))))) + 0x2))
  t130 = zext<?>(v6310)
  t131 = zext<?>(v6313)
  t132 = zext<?>(v6325)
  t133 = zext<?>(v6333)
  t134 = (v9771 ^ v9767)
  t135 = (v9773 * v9767)
  t136 = (v9784 >> 0x3c)
  t137 = (v9793 >> 0x20)
  t138 = (v9795 >> (zext<64>(extract<7:0>(v9786)) & 0x3f))
  t139 = (v9802 ^ v9780)
  t140 = (v9829 * v9767)
  t141 = (v9842 ^ v9840)
  t142 = (v9844 * v9840)
  t143 = (v9855 >> 0x3c)
  t144 = (v9864 >> 0x20)
  t145 = (v9866 >> (zext<64>(extract<7:0>(v9857)) & 0x3f))
  t146 = (v9873 ^ v9851)
  t147 = (v9880 * v9840)
  t148 = (v9887 ^ v9836)
  t149 = (v9898 ^ v9891)
  t150 = (v9909 ^ v9907)
  t151 = (v9911 * v9907)
  t152 = (v9922 >> 0x3c)
  t153 = (v9931 >> 0x20)
  t154 = (v9933 >> (zext<64>(extract<7:0>(v9924)) & 0x3f))
  t155 = (v9940 ^ v9918)
  t156 = (v9947 * v9907)
  t157 = (v9954 ^ v9836)
  t158 = (v9967 ^ v9965)
  t159 = (v9969 * v9965)
  t160 = (v9980 >> 0x3c)
  t161 = (v9989 >> 0x20)
  t162 = (v9991 >> (zext<64>(extract<7:0>(v9982)) & 0x3f))
  t163 = (v10005 ^ v9958)
  t164 = (v10007 | v9900)
  t165 = (v9998 ^ v9976)
  t166 = (v10021 * v9965)
  t167 = (v10028 ^ v9836)
  t168 = (v10039 ^ v10032)
  t169 = (v10041 | v10014)
  t170 = concat(0x0, ((v10100 == 1) ? 0x1 : 0x0))
  t171 = (v10108 ^ v10106)
  t172 = (v10110 * v10106)
  t173 = (v10121 >> 0x3c)
  t174 = (v10130 >> 0x20)
  t175 = (v10132 >> (zext<64>(extract<7:0>(v10123)) & 0x3f))
  t176 = zext<?>(v10146)
  t177 = (v10139 ^ v10117)
  t178 = (v10165 * v10106)
  t179 = (v10172 ^ v9836)
  t180 = (v10176 - v10183)
  t181 = (v10199 + v10191)
  t182 = (v10201 * v10147)
  t183 = (v10209 + v10183)
  t184 = (v10248 ^ v10244)
  t185 = (v10250 * v10244)
  t186 = (v10261 >> 0x3c)
  t187 = (v10270 >> 0x20)
  t188 = (v10272 >> (zext<64>(extract<7:0>(v10263)) & 0x3f))
  t189 = (v10288 ^ v10286)
  t190 = (v10290 * v10286)
  t191 = (v10301 >> 0x3c)
  t192 = (v10310 >> 0x20)
  t193 = (v10312 >> (zext<64>(extract<7:0>(v10303)) & 0x3f))
  t194 = (v10279 ^ v10257)
  t195 = (v10326 * v10244)
  t196 = (v10319 ^ v10297)
  t197 = (v10337 * v10286)
  t198 = (v10333 ^ v10344)
  t199 = (v10355 ^ v10348)
  t200 = (v10366 ^ v10364)
  t201 = (v10368 * v10364)
  t202 = (v10379 >> 0x3c)
  t203 = (v10388 >> 0x20)
  t204 = (v10390 >> (zext<64>(extract<7:0>(v10381)) & 0x3f))
  t205 = (v10397 ^ v10375)
  t206 = (v10404 * v10364)
  t207 = (v10411 ^ v10344)
  t208 = (v10422 ^ v10415)
  t209 = (v10433 ^ v10431)
  t210 = (v10435 * v10431)
  t211 = (v10446 >> 0x3c)
  t212 = (v10455 >> 0x20)
  t213 = (v10457 >> (zext<64>(extract<7:0>(v10448)) & 0x3f))
  t214 = (v10424 | v10357)
  t215 = (v10464 ^ v10442)
  t216 = (v10478 * v10431)
  t217 = (v10485 ^ v10344)
  t218 = (v10496 ^ v10489)
  t219 = (v10514 - v10236)
  t220 = (v10498 | v10471)
  t221 = concat(0x0, ((v10553 == 1) ? 0x1 : 0x0))
  t222 = zext<?>(v10557)
  t223 = (v10578 ^ v10576)
  t224 = (v10580 * v10576)
  t225 = (v10591 >> 0x3c)
  t226 = (v10600 >> 0x20)
  t227 = (v10602 >> (zext<64>(extract<7:0>(v10593)) & 0x3f))
  t228 = (v10609 ^ v10587)
  t229 = (v10616 * v10576)
  t230 = (v10623 ^ v10344)
  t231 = (v10645 - v10236)
  t232 = (v10647 - v10537)
  t233 = (v10663 + v10655)
  t234 = (v10665 * v10558)
  t235 = (v10537 + v10934)
  t236 = (v10947 + v10236)
  t237 = (v10957 - v10949)
  t238 = (v11078 - v10236)
  t239 = (v11080 - v10537)
  t240 = (v11088 - v10934)
  t241 = (v11096 - v10980)
  t242 = (v10949 + v2805)
  t243 = (v11112 + v10980)
  t244 = (v11128 + v11120)
  t245 = (v11104 + v11138)
  t246 = (v11193 - v9769)
  t247 = zext<?>(v11451)
  t248 = zext<?>(v11462)
  t249 = zext<?>(v11575)
  t250 = zext<?>(v11603)
  t251 = zext<?>(v11626)
  t252 = zext<?>(v11634)
  t253 = zext<?>(v11645)
  t254 = zext<?>(v11656)
  t255 = zext<?>(v11664)
  t256 = zext<?>(v11673)
  t257 = zext<?>(v11682)
  t258 = zext<?>(v11691)
  t259 = zext<?>(v11702)
  t260 = zext<?>(v11932)
  t261 = zext<?>(v11947)
  t262 = zext<?>(v11962)
  t263 = zext<?>(v11981)
  t264 = zext<?>(v12000)
  t265 = zext<?>(v12015)
  t266 = zext<?>(v12234)
  t267 = zext<?>(v12377)
  t268 = concat(0x0, (((~(v12996) & ~(v13000)) == 1) ? 0x1 : 0x0))
  t269 = concat(0x0, (((~(v13243) & ~(v13247)) == 1) ? 0x1 : 0x0))
  t270 = zext<?>(v13284)
  t271 = zext<?>(v13530)
  t272 = zext<?>(v13533)
  t273 = zext<?>(v13560)
  t274 = zext<?>(v13591)
  t275 = concat(0x0, (((~(v13617) & ~(v13621)) == 1) ? 0x1 : 0x0))
  t276 = zext<?>(v13625)
  t277 = zext<?>(v13709)
  t278 = zext<?>(v13745)
  t279 = zext<?>(v13778)
  t280 = zext<?>(v13781)
  t281 = zext<?>(v13791)
  t282 = zext<?>(v13808)
  t283 = zext<?>(v13823)
  t284 = zext<?>(v13839)
  t285 = zext<?>(v13850)
  t286 = zext<?>(v13879)
  t287 = concat(0x0, (((~(v13899) & ~(v13903)) == 1) ? 0x1 : 0x0))
  t288 = zext<?>(v13907)
  t289 = zext<?>(v13936)
  t290 = zext<?>(v13944)
  t291 = zext<?>(v13947)
  t292 = zext<?>(v13966)
  t293 = zext<?>(v13981)
  t294 = zext<?>(v13990)
  t295 = zext<?>(v13999)
  t296 = (v13991 << 0x1a)
  t297 = (v13895 | v14014)
  t298 = zext<?>(v14598)
  t299 = zext<?>(v14601)
  t300 = concat(0x0, ((v14608 == 1) ? 0x1 : 0x0))
  t301 = zext<?>(v14612)
  t302 = concat(0x0, (((~(v14633) & ~(v14637)) == 1) ? 0x1 : 0x0))
  t303 = zext<?>(v14641)
  t304 = zext<?>(v14719)
  t305 = zext<?>(v14722)
  t306 = concat(0x0, ((v14729 == 1) ? 0x1 : 0x0))
  t307 = zext<?>(v14733)
  t308 = concat(0x0, (((~(v14754) & ~(v14758)) == 1) ? 0x1 : 0x0))
  t309 = zext<?>(v14762)
  t310 = concat(0x0, (((~(v14844) & ~(v14848)) == 1) ? 0x1 : 0x0))
  t311 = concat(0x0, ((v14865 == 1) ? 0x1 : 0x0))
  t312 = zext<?>(v14869)
  t313 = zext<?>(v14877)
  t314 = zext<?>(v14892)
  t315 = concat(0x0, ((v14906 == 1) ? 0x1 : 0x0))
  t316 = zext<?>(v14910)
  t317 = concat(0x0, (((~(v14929) & ~(v14933)) == 1) ? 0x1 : 0x0))
  t318 = zext<?>(v14937)
  t319 = zext<?>(v14993)
  t320 = concat(extract<63:16>(v15034), ((extract<15:0>(v14641) + extract<15:0>(v14762)) + zext<?>(v15044)))
  t321 = zext<?>(v15086)
  t322 = (v15095 & v14021)
  t323 = (v15087 << 0x34)
  t324 = (v15104 | v15097)
  t325 = (v15136 * v15129)
  t326 = (v15142 | v10147)
  t327 = (v15151 * v15111)
  t328 = (v15157 * v15159)
  t329 = (v15138 + v15153)
  t330 = (v15203 + v15187)
  t331 = (v15223 | v10558)
  t332 = (v15232 | v15144)
  t333 = (v15197 * v15234)
  t334 = (v15179 + v15252)
  t335 = (v15205 - v15252)
  t336 = (v15221 - v15252)
  t337 = (v15256 + v15282)
  t338 = (v15272 - v15282)
  t339 = (v15395 >> 0x3a)
  t340 = (v15410 * v15397)
  t341 = (v15397 * v15416)
  t342 = (v15498 + v15442)
  t343 = (v15500 * v15144)
  t344 = (v15514 * v15144)
  t345 = (v15484 * v15225)
  t346 = -(v15522)
  t347 = (v15549 + v15541)
  t348 = (v15551 * v15225)
  t349 = (v15225 | v15280)
  t350 = (v15442 + v15393)
  t351 = (v15570 - v15508)
  t352 = (v15572 * v15563)
  t353 = (v15393 * v15584)
  t354 = (v15586 + v15442)
  t355 = (v15590 - v15508)
  t356 = (v15508 + v15428)
  t357 = (v15598 - v15580)
  t358 = (v15606 + v15580)
  t359 = (v15663 * v15665)
  t360 = (v15697 * v15665)
  t361 = (v15665 * v15695)
  t362 = (v15707 * v15715)
  t363 = (v15681 + v15717)
  t364 = -(v15717)
  t365 = (v15703 + v15737)
  t366 = (v15747 + v15739)
  t367 = (v15749 + v15729)
  t368 = (v15721 + v15767)
  t369 = (v15729 - v15767)
  t370 = (v15814 + v15822)
  t371 = (v15824 * v15715)
  t372 = (v15812 + v15826)
  t373 = (v15737 - v15830)
  t374 = (v15848 + v15838)
  t375 = (v15858 * v15822)
  t376 = (v15860 + v15814)
  t377 = (v15864 - v15872)
  t378 = (v15878 - v15826)
  t379 = (v15872 + v15846)
  t380 = (v15902 + v15894)
  t381 = (v15939 - v15947)
  t382 = (v15949 + v15957)
  t383 = (v15969 + v15947)
  t384 = (v15985 + v15977)
  t385 = (v16018 + v10627)
  t386 = (v16020 * v10558)
  t387 = (v16044 + v16028)
  t388 = (v15541 - v15559)
  t389 = (v16079 + v16071)
  t390 = (v16071 - v16089)
  t391 = (v16105 + v15522)
  t392 = (v16113 + v15559)
  t393 = (v16121 + v16089)
  t394 = (v16145 + v16137)
  t395 = (v16147 + v11163)
  t396 = extract<63:56>(v2048)
  t397 = extract<55:48>(v2048)
  t398 = extract<47:40>(v2048)
  t399 = extract<39:32>(v2048)
  t400 = extract<31:24>(v2048)
  t401 = extract<23:16>(v2048)
  t402 = extract<15:8>(v2048)
  t403 = extract<63:56>(v2050)
  t404 = extract<55:48>(v2050)
  t405 = extract<47:40>(v2050)
  t406 = extract<39:32>(v2050)
  t407 = extract<31:24>(v2050)
  t408 = extract<23:16>(v2050)
  t409 = extract<15:8>(v2050)
  t410 = extract<63:56>(v2054)
  t411 = extract<55:48>(v2054)
  t412 = extract<47:40>(v2054)
  t413 = extract<39:32>(v2054)
  t414 = extract<31:24>(v2054)
  t415 = extract<23:16>(v2054)
  t416 = extract<15:8>(v2054)
  t417 = extract<63:56>(v2058)
  t418 = extract<55:48>(v2058)
  t419 = extract<47:40>(v2058)
  t420 = extract<39:32>(v2058)
  t421 = extract<31:24>(v2058)
  t422 = extract<23:16>(v2058)
  t423 = extract<15:8>(v2058)
  t424 = extract<63:56>(v2056)
  t425 = extract<55:48>(v2056)
  t426 = extract<47:40>(v2056)
  t427 = extract<39:32>(v2056)
  t428 = extract<31:24>(v2056)
  t429 = extract<23:16>(v2056)
  t430 = extract<15:8>(v2056)
  t431 = extract<63:56>(v2051)
  t432 = extract<55:48>(v2051)
  t433 = extract<47:40>(v2051)
  t434 = extract<39:32>(v2051)
  t435 = extract<31:24>(v2051)
  t436 = extract<23:16>(v2051)
  t437 = extract<15:8>(v2051)
  t438 = extract<63:56>(v2053)
  t439 = extract<55:48>(v2053)
  t440 = extract<47:40>(v2053)
  t441 = extract<39:32>(v2053)
  t442 = extract<31:24>(v2053)
  t443 = extract<23:16>(v2053)
  t444 = extract<15:8>(v2053)
  t445 = extract<63:56>(v2055)
  t446 = extract<55:48>(v2055)
  t447 = extract<47:40>(v2055)
  t448 = extract<39:32>(v2055)
  t449 = extract<31:24>(v2055)
  t450 = extract<23:16>(v2055)
  t451 = extract<15:8>(v2055)
  t452 = extract<63:56>(v2057)
  t453 = extract<55:48>(v2057)
  t454 = extract<47:40>(v2057)
  t455 = extract<39:32>(v2057)
  t456 = extract<31:24>(v2057)
  t457 = extract<23:16>(v2057)
  t458 = extract<15:8>(v2057)
  t459 = extract<63:56>(v2403)
  t460 = extract<55:48>(v2403)
  t461 = extract<47:40>(v2403)
  t462 = extract<39:32>(v2403)
  t463 = extract<31:24>(v2403)
  t464 = extract<23:16>(v2403)
  t465 = extract<15:8>(v2403)
  t466 = extract<63:56>(v2059)
  t467 = extract<55:48>(v2059)
  t468 = extract<47:40>(v2059)
  t469 = extract<39:32>(v2059)
  t470 = extract<31:24>(v2059)
  t471 = extract<23:16>(v2059)
  t472 = extract<15:8>(v2059)
  t473 = extract<63:56>(v2049)
  t474 = extract<55:48>(v2049)
  t475 = extract<47:40>(v2049)
  t476 = extract<39:32>(v2049)
  t477 = extract<31:24>(v2049)
  t478 = extract<23:16>(v2049)
  t479 = extract<15:8>(v2049)
  t480 = extract<63:56>(v2818)
  t481 = extract<55:48>(v2818)
  t482 = extract<47:40>(v2818)
  t483 = extract<39:32>(v2818)
  t484 = extract<31:24>(v2818)
  t485 = extract<23:16>(v2818)
  t486 = extract<15:8>(v2818)
  t487 = extract<63:56>(v2831)
  t488 = extract<55:48>(v2831)
  t489 = extract<47:40>(v2831)
  t490 = extract<39:32>(v2831)
  t491 = extract<31:24>(v2831)
  t492 = extract<23:16>(v2831)
  t493 = extract<15:8>(v2831)
  t494 = extract<63:56>(v2954)
  t495 = extract<55:48>(v2954)
  t496 = extract<47:40>(v2954)
  t497 = extract<39:32>(v2954)
  t498 = extract<31:24>(v2954)
  t499 = extract<23:16>(v2954)
  t500 = extract<15:8>(v2954)
  t501 = extract<63:56>(v2997)
  t502 = extract<55:48>(v2997)
  t503 = extract<47:40>(v2997)
  t504 = extract<39:32>(v2997)
  t505 = extract<31:24>(v2997)
  t506 = extract<23:16>(v2997)
  t507 = extract<15:8>(v2997)
  t508 = extract<63:56>(v3010)
  t509 = extract<55:48>(v3010)
  t510 = extract<47:40>(v3010)
  t511 = extract<39:32>(v3010)
  t512 = extract<31:24>(v3010)
  t513 = extract<23:16>(v3010)
  t514 = extract<15:8>(v3010)
  t515 = extract<63:56>(v3023)
  t516 = extract<55:48>(v3023)
  t517 = extract<47:40>(v3023)
  t518 = extract<39:32>(v3023)
  t519 = extract<31:24>(v3023)
  t520 = extract<23:16>(v3023)
  t521 = extract<15:8>(v3023)
  t522 = (extract<31:0>(v4906) * 0xbecaf6bb)
  t523 = (0x400 & v4913)
  t524 = extract<31:0>((v4767 + v4914))
  t525 = extract<63:56>(v4921)
  t526 = extract<55:48>(v4921)
  t527 = extract<47:40>(v4921)
  t528 = extract<39:32>(v4921)
  t529 = extract<31:24>(v4920)
  t530 = extract<23:16>(v4920)
  t531 = extract<15:8>(v4920)
  t532 = (v4928 - v4920)
  t533 = (v4948 - v4920)
  t534 = (v4928 & 0x3ff)
  t535 = (v4957 & 0x103)
  t536 = (v4989 + v4989)
  t537 = -(v4999)
  t538 = extract<31:0>((v4958 + v5009))
  t539 = (v5017 + 0x103)
  t540 = extract<31:0>((v4958 + v4997))
  t541 = (v4957 & 0x3ff)
  t542 = (v5029 & 0x3ff)
  t543 = (v5020 & 0x3ff)
  t544 = extract<63:56>(v4931)
  t545 = extract<55:48>(v4931)
  t546 = extract<47:40>(v4931)
  t547 = extract<39:32>(v4931)
  t548 = extract<31:24>(v4913)
  t549 = extract<23:16>(v4913)
  t550 = extract<15:8>(v4913)
  t551 = (v4913 >> 0xa)
  t552 = (0x1 + v5106)
  t553 = (v4920 >> 0x9)
  t554 = -(extract<15:0>(v4977))
  t555 = (extract<15:0>(v5036) - extract<15:0>(v4977))
  t556 = extract<31:0>(v5165)
  t557 = (v5114 + extract<31:0>(v5148))
  t558 = (v5174 & 0x3ff)
  t559 = (v5174 - v5125)
  t560 = (v5193 - extract<31:0>(v5165))
  t561 = (v5202 & 0x3ff)
  t562 = extract<31:24>(v5213)
  t563 = extract<23:16>(v5213)
  t564 = extract<15:8>(v5213)
  t565 = (v5044 - 0x103)
  t566 = (v5202 & 0x73)
  t567 = (v5251 + v5251)
  t568 = (extract<15:0>(v5052) - extract<15:0>(v5044))
  t569 = extract<31:0>(v5283)
  t570 = extract<31:0>((v5203 + v5247))
  t571 = (v5292 + 0x73)
  t572 = (v5295 - extract<31:0>(v5283))
  t573 = (v5306 - v5259)
  t574 = (v5315 << 0xa)
  t575 = (v5326 | v5052)
  t576 = extract<31:24>(v5334)
  t577 = extract<23:16>(v5334)
  t578 = extract<15:8>(v5334)
  t579 = (v5295 & 0x3ff)
  t580 = (v5315 & 0x3ff)
  t581 = extract<31:24>(v5359)
  t582 = extract<23:16>(v5359)
  t583 = extract<15:8>(v5359)
  t584 = (v4913 >> 0x14)
  t585 = extract<31:24>(v5399)
  t586 = extract<23:16>(v5399)
  t587 = extract<15:8>(v5399)
  t588 = extract<7:0>(v5399)
  t589 = (v4920 >> 0x13)
  t590 = extract<31:24>(v5426)
  t591 = extract<23:16>(v5426)
  t592 = extract<15:8>(v5426)
  t593 = (0x1 - extract<15:0>(v5185))
  t594 = extract<31:0>(v5458)
  t595 = extract<31:0>(v5148)
  t596 = (v5106 + extract<31:0>(v5148))
  t597 = (v5474 & 0x3ff)
  t598 = extract<31:0>(v5511)
  t599 = (extract<31:0>(v5511) & extract<31:0>(v5148))
  t600 = (v5520 | extract<31:0>(v5458))
  t601 = (v5399 + v5528)
  t602 = (v5536 & 0x3ff)
  t603 = extract<31:24>(v5549)
  t604 = extract<23:16>(v5549)
  t605 = extract<15:8>(v5549)
  t606 = extract<7:0>(v5549)
  t607 = (v5536 - v5426)
  t608 = (v5508 & 0x3ff)
  t609 = extract<31:0>(v5587)
  t610 = (extract<31:0>(v5587) & extract<31:0>(v5247))
  t611 = (extract<15:0>(v5351) - 0x73)
  t612 = ((v5615 == 1) ? 0x1 : 0x0)
  t613 = extract<31:0>(v5621)
  t614 = (v5596 | extract<31:0>(v5621))
  t615 = (extract<15:0>(v5213) - extract<15:0>(v5185))
  t616 = extract<31:0>(v5653)
  t617 = (v5125 + v5665)
  t618 = -(v5668)
  t619 = (v5677 & 0x3ff)
  t620 = extract<31:0>(v5700)
  t621 = (v5702 & v5665)
  t622 = (v5705 | v5655)
  t623 = (v5564 - v5713)
  t624 = (v5721 & 0x3ff)
  t625 = (v5630 + v5721)
  t626 = (v5721 + v5721)
  t627 = (v5749 & 0x1a4)
  t628 = (extract<15:0>(v5359) - extract<15:0>(v5351))
  t629 = extract<31:0>(v5781)
  t630 = (((~(v5775) & ~(v5779)) == 1) ? 0x1 : 0x0)
  t631 = extract<31:0>(v5812)
  t632 = (v5814 & v5800)
  t633 = (v5817 | v5783)
  t634 = (0x2d2 + v5740)
  t635 = (v5835 - v5758)
  t636 = (v5846 - v5825)
  t637 = (v5855 << 0x14)
  t638 = (v5334 & 0xfffff)
  t639 = (v5878 | v5866)
  t640 = extract<31:24>(v5886)
  t641 = extract<23:16>(v5886)
  t642 = extract<15:8>(v5886)
  t643 = (v5835 & 0x3ff)
  t644 = (v5855 & 0x3ff)
  t645 = extract<31:24>(v5911)
  t646 = extract<23:16>(v5911)
  t647 = extract<15:8>(v5911)
  t648 = (v4913 >> 0x1e)
  t649 = (v4920 >> 0x1d)
  t650 = extract<63:56>(v5957)
  t651 = extract<55:48>(v5957)
  t652 = extract<47:40>(v5957)
  t653 = extract<39:32>(v5957)
  t654 = extract<31:24>(v5956)
  t655 = extract<23:16>(v5956)
  t656 = extract<15:8>(v5956)
  t657 = -(extract<15:0>(v5549))
  t658 = (v5528 + v5399)
  t659 = (v6007 & 0x3ff)
  t660 = (v5903 - 0x2d2)
  t661 = (v5740 & 0x3ff)
  t662 = (extract<15:0>(v5732) - extract<15:0>(v5549))
  t663 = (v5713 + v5426)
  t664 = -(v6123)
  t665 = (v6132 & 0x3ff)
  t666 = (v5825 | v5758)
  t667 = (v5732 >> 0x9)
  t668 = -(v6174)
  t669 = (v6197 & 0x3ff)
  t670 = (extract<15:0>(v5911) - extract<15:0>(v5903))
  t671 = ((((extract<7:0>(v5946) + ((((v6021 == 1) ? 0x1 : 0x0) & ((((~(v5452) & ~(v5456)) == 1) ? 0x1 : 0x0) | (((v5495 == 1) ? 0x1 : 0x0) & v5471))) | (((~(v5979) & ~(v5983)) == 1) ? 0x1 : 0x0))) + ((((v6078 == 1) ? 0x1 : 0x0) & (((v5615 == 1) ? 0x1 : 0x0) | (((v5585 == 1) ? 0x1 : 0x0) & v5505))) | ((v6043 == 1) ? 0x1 : 0x0))) - (((extract<7:0>(v6189) + v5972) + ((((v6146 == 1) ? 0x1 : 0x0) & ((((~(v5647) & ~(v5651)) == 1) ? 0x1 : 0x0) | (((v5698 == 1) ? 0x1 : 0x0) & v5171))) | (((~(v6098) & ~(v6102)) == 1) ? 0x1 : 0x0))) + ((((~(v6224) & ~(v6228)) == 1) ? 0x1 : 0x0) | (((v6211 == 1) ? 0x1 : 0x0) & ((((~(v5775) & ~(v5779)) == 1) ? 0x1 : 0x0) | (((v5810 == 1) ? 0x1 : 0x0) & v5289)))))) + 0x2)
  t672 = zext<?>(v6309)
  t673 = (v6310 << 0x1e)
  t674 = (v5886 & 0x3fffffff)
  t675 = (v6325 | v6313)
  t676 = extract<31:24>(v6333)
  t677 = extract<23:16>(v6333)
  t678 = extract<15:8>(v6333)
  t679 = (extract<31:0>(v10104) & 0x1)
  t680 = extract<63:56>(v10147)
  t681 = extract<55:48>(v10147)
  t682 = extract<47:40>(v10147)
  t683 = extract<39:32>(v10147)
  t684 = extract<31:24>(v10146)
  t685 = extract<23:16>(v10146)
  t686 = extract<15:8>(v10146)
  t687 = (0x1 & extract<31:0>(v10555))
  t688 = extract<63:56>(v10558)
  t689 = extract<55:48>(v10558)
  t690 = extract<47:40>(v10558)
  t691 = extract<39:32>(v10558)
  t692 = extract<31:24>(v10557)
  t693 = extract<23:16>(v10557)
  t694 = extract<15:8>(v10557)
  t695 = extract<63:56>(v10627)
  t696 = extract<55:48>(v10627)
  t697 = extract<47:40>(v10627)
  t698 = extract<39:32>(v10627)
  t699 = extract<31:24>(v10627)
  t700 = extract<23:16>(v10627)
  t701 = extract<15:8>(v10627)
  t702 = extract<63:56>(v11163)
  t703 = extract<55:48>(v11163)
  t704 = extract<47:40>(v11163)
  t705 = extract<39:32>(v11163)
  t706 = extract<31:24>(v11163)
  t707 = extract<23:16>(v11163)
  t708 = extract<15:8>(v11163)
  t709 = extract<63:56>(v11223)
  t710 = extract<55:48>(v11223)
  t711 = extract<47:40>(v11223)
  t712 = extract<39:32>(v11223)
  t713 = extract<31:24>(v11223)
  t714 = extract<23:16>(v11223)
  t715 = extract<15:8>(v11223)
  t716 = extract<31:0>((v11433 + v11449))
  t717 = (v11451 - 0x800)
  t718 = (v11462 - 0x800)
  t719 = extract<31:0>((v11576 + v11601))
  t720 = (v11575 & 0x7a3a7ee2)
  t721 = (v11626 + v11626)
  t722 = (v11603 - v11634)
  t723 = (v11645 & 0xde2127)
  t724 = (v11656 + v11656)
  t725 = -(v11634)
  t726 = (v11673 + v11603)
  t727 = (v11682 + 0x2de2127)
  t728 = (v11691 - v11664)
  t729 = (v11603 & 0x3ffffff)
  t730 = extract<31:24>(v11932)
  t731 = extract<23:16>(v11932)
  t732 = extract<15:8>(v11932)
  t733 = extract<7:0>(v11932)
  t734 = (v11575 & 0x3ffffff)
  t735 = extract<31:24>(v11947)
  t736 = extract<23:16>(v11947)
  t737 = extract<15:8>(v11947)
  t738 = extract<7:0>(v11947)
  t739 = extract<63:56>(v11963)
  t740 = extract<55:48>(v11963)
  t741 = extract<47:40>(v11963)
  t742 = extract<39:32>(v11963)
  t743 = extract<31:24>(v11962)
  t744 = extract<23:16>(v11962)
  t745 = extract<15:8>(v11962)
  t746 = (v11645 & 0x3ffffff)
  t747 = extract<63:56>(v11982)
  t748 = extract<55:48>(v11982)
  t749 = extract<47:40>(v11982)
  t750 = extract<39:32>(v11982)
  t751 = extract<31:24>(v11981)
  t752 = extract<23:16>(v11981)
  t753 = extract<15:8>(v11981)
  t754 = (v11691 & 0x3ffffff)
  t755 = extract<31:24>(v12000)
  t756 = extract<23:16>(v12000)
  t757 = extract<15:8>(v12000)
  t758 = extract<7:0>(v12000)
  t759 = (v11702 & 0x3ffffff)
  t760 = extract<63:56>(v12016)
  t761 = extract<55:48>(v12016)
  t762 = extract<47:40>(v12016)
  t763 = extract<39:32>(v12016)
  t764 = extract<31:24>(v12015)
  t765 = extract<23:16>(v12015)
  t766 = extract<15:8>(v12015)
  t767 = (v4913 >> 0x1a)
  t768 = extract<63:56>(v12235)
  t769 = extract<55:48>(v12235)
  t770 = extract<47:40>(v12235)
  t771 = extract<39:32>(v12235)
  t772 = extract<31:24>(v12234)
  t773 = extract<23:16>(v12234)
  t774 = extract<15:8>(v12234)
  t775 = (0x1e + v12234)
  t776 = -(v11947)
  t777 = extract<31:0>(v13002)
  t778 = (v11962 - v11932)
  t779 = extract<31:0>(v13249)
  t780 = (v4913 >> 0x19)
  t781 = (v12377 + v13530)
  t782 = (v13533 + extract<31:0>(v13249))
  t783 = (v13560 & 0x3ffffff)
  t784 = extract<31:24>(v13591)
  t785 = extract<23:16>(v13591)
  t786 = extract<15:8>(v13591)
  t787 = (v11981 - v11932)
  t788 = extract<31:0>(v13623)
  t789 = (((~(v13617) & ~(v13621)) == 1) ? 0x1 : 0x0)
  t790 = (v12234 + v13530)
  t791 = (v11962 >> 0x19)
  t792 = extract<31:0>((v13746 + (v13770 * 0x2)))
  t793 = (v13778 & 0x3d)
  t794 = (v13709 & 0x3ffffff)
  t795 = extract<31:24>(v13791)
  t796 = extract<23:16>(v13791)
  t797 = extract<15:8>(v13791)
  t798 = extract<7:0>(v13791)
  t799 = extract<31:24>(v13808)
  t800 = extract<23:16>(v13808)
  t801 = extract<15:8>(v13808)
  t802 = extract<7:0>(v13808)
  t803 = (v13781 + v13625)
  t804 = extract<31:24>(v13823)
  t805 = extract<23:16>(v13823)
  t806 = extract<15:8>(v13823)
  t807 = (v13560 - v13823)
  t808 = (v13839 & 0x3ffffff)
  t809 = extract<31:24>(v13850)
  t810 = extract<23:16>(v13850)
  t811 = extract<15:8>(v13850)
  t812 = (v12000 - v11981)
  t813 = ((v13839 + 0x1d) + zext<?>(v13871))
  t814 = (v12015 - v12000)
  t815 = extract<31:0>(v13905)
  t816 = (v11981 >> 0x19)
  t817 = extract<31:0>((v13937 + (v13840 * 0x2)))
  t818 = (v13944 & 0x3b)
  t819 = extract<31:24>(v13947)
  t820 = extract<23:16>(v13947)
  t821 = extract<15:8>(v13947)
  t822 = (v13879 & 0x3ffffff)
  t823 = extract<31:24>(v13966)
  t824 = extract<23:16>(v13966)
  t825 = extract<15:8>(v13966)
  t826 = (v13879 - v13907)
  t827 = (v13981 - v13947)
  t828 = (0x3ffffff & v13990)
  t829 = extract<31:24>(v13999)
  t830 = extract<23:16>(v13999)
  t831 = extract<15:8>(v13999)
  t832 = extract<63:56>(v14021)
  t833 = extract<55:48>(v14021)
  t834 = extract<47:40>(v14021)
  t835 = extract<39:32>(v14021)
  t836 = extract<31:24>(v14021)
  t837 = extract<23:16>(v14021)
  t838 = extract<15:8>(v14021)
  t839 = (v12234 + v14598)
  t840 = (extract<31:0>(v14610) & v14598)
  t841 = -(v13791)
  t842 = (extract<31:0>(v14639) | v14612)
  t843 = (0x1e + v14719)
  t844 = (extract<31:0>(v14731) & v14719)
  t845 = (v13808 - v13591)
  t846 = (extract<31:0>(v14760) | v14733)
  t847 = (v13850 - v13591)
  t848 = (extract<31:0>(v14867) & extract<31:0>(v13623))
  t849 = (v14869 | extract<31:0>(v14850))
  t850 = extract<31:24>((v13947 + v14892))
  t851 = extract<23:16>((v13947 + v14892))
  t852 = extract<15:8>((v13947 + v14892))
  t853 = (v13947 + v14892)
  t854 = (extract<31:0>(v14908) & v14892)
  t855 = (v13999 - v13966)
  t856 = (extract<31:0>(v14935) | v14910)
  t857 = (v14877 + v14937)
  t858 = (v13966 - v13850)
  t859 = extract<63:56>(v15060)
  t860 = extract<55:48>(v15060)
  t861 = extract<47:40>(v15060)
  t862 = extract<39:32>(v15060)
  t863 = extract<31:24>(v15060)
  t864 = extract<23:16>(v15060)
  t865 = extract<15:8>(v15060)
  t866 = extract<63:56>(v15073)
  t867 = extract<55:48>(v15073)
  t868 = extract<47:40>(v15073)
  t869 = extract<39:32>(v15073)
  t870 = extract<31:24>(v15073)
  t871 = extract<23:16>(v15073)
  t872 = extract<15:8>(v15073)
  t873 = (extract<31:0>(v15050) - v14993)
  t874 = extract<63:56>(v15234)
  t875 = extract<55:48>(v15234)
  t876 = extract<47:40>(v15234)
  t877 = extract<39:32>(v15234)
  t878 = extract<31:24>(v15234)
  t879 = extract<23:16>(v15234)
  t880 = extract<15:8>(v15234)
  t881 = extract<63:56>(v15306)
  t882 = extract<55:48>(v15306)
  t883 = extract<47:40>(v15306)
  t884 = extract<39:32>(v15306)
  t885 = extract<31:24>(v15306)
  t886 = extract<23:16>(v15306)
  t887 = extract<15:8>(v15306)
  t888 = extract<63:56>(v15526)
  t889 = extract<55:48>(v15526)
  t890 = extract<47:40>(v15526)
  t891 = extract<39:32>(v15526)
  t892 = extract<31:24>(v15526)
  t893 = extract<23:16>(v15526)
  t894 = extract<15:8>(v15526)
  t895 = extract<63:56>(v15636)
  t896 = extract<55:48>(v15636)
  t897 = extract<47:40>(v15636)
  t898 = extract<39:32>(v15636)
  t899 = extract<31:24>(v15636)
  t900 = extract<23:16>(v15636)
  t901 = extract<15:8>(v15636)
  t902 = extract<63:56>(v15791)
  t903 = extract<55:48>(v15791)
  t904 = extract<47:40>(v15791)
  t905 = extract<39:32>(v15791)
  t906 = extract<31:24>(v15791)
  t907 = extract<23:16>(v15791)
  t908 = extract<15:8>(v15791)
  t909 = extract<63:56>(v15916)
  t910 = extract<55:48>(v15916)
  t911 = extract<47:40>(v15916)
  t912 = extract<39:32>(v15916)
  t913 = extract<31:24>(v15916)
  t914 = extract<23:16>(v15916)
  t915 = extract<15:8>(v15916)
  t916 = extract<63:56>(v15999)
  t917 = extract<55:48>(v15999)
  t918 = extract<47:40>(v15999)
  t919 = extract<39:32>(v15999)
  t920 = extract<31:24>(v15999)
  t921 = extract<23:16>(v15999)
  t922 = extract<15:8>(v15999)
  t923 = extract<63:56>(v16052)
  t924 = extract<55:48>(v16052)
  t925 = extract<47:40>(v16052)
  t926 = extract<39:32>(v16052)
  t927 = extract<31:24>(v16052)
  t928 = extract<23:16>(v16052)
  t929 = extract<15:8>(v16052)
  t930 = extract<7:0>(v16221)
  t931 = (0x2 * extract<7:0>(v16221))
  t932 = (0x3 * extract<7:0>(v16221))
  t933 = (0x4 * extract<7:0>(v16221))
  t934 = (0x5 * extract<7:0>(v16221))
  t935 = (0x6 * extract<7:0>(v16221))
  t936 = (0x7 * extract<7:0>(v16221))
  t937 = (0x8 * extract<7:0>(v16221))
  t938 = (0x9 * extract<7:0>(v16221))
  t939 = (0xa * extract<7:0>(v16221))
  t940 = (0xb * extract<7:0>(v16221))
  t941 = (0xc * extract<7:0>(v16221))
  t942 = (0xd * extract<7:0>(v16221))
  t943 = (0xe * extract<7:0>(v16221))
  t944 = (0xf * extract<7:0>(v16221))
  t945 = (0x10 * extract<7:0>(v16221))
  t946 = (0x11 * extract<7:0>(v16221))
  t947 = (0x12 * extract<7:0>(v16221))
  t948 = (0x13 * extract<7:0>(v16221))
  t949 = (0x14 * extract<7:0>(v16221))
  t950 = (0x15 * extract<7:0>(v16221))
  t951 = (0x16 * extract<7:0>(v16221))
  t952 = (0x17 * extract<7:0>(v16221))
  t953 = (0x18 * extract<7:0>(v16221))
  t954 = (0x19 * extract<7:0>(v16221))
  t955 = (0x1a * extract<7:0>(v16221))
  t956 = (0x1b * extract<7:0>(v16221))
  t957 = (0x1c * extract<7:0>(v16221))
  t958 = (0x1d * extract<7:0>(v16221))
  t959 = (0x1e * extract<7:0>(v16221))
  t960 = (0x1f * extract<7:0>(v16221))
  t961 = (0x20 * extract<7:0>(v16221))
  t962 = (0x21 * extract<7:0>(v16221))
  t963 = (0x22 * extract<7:0>(v16221))
  t964 = (0x23 * extract<7:0>(v16221))
  t965 = (0x24 * extract<7:0>(v16221))
  t966 = (0x25 * extract<7:0>(v16221))
  t967 = (0x26 * extract<7:0>(v16221))
  t968 = (0x27 * extract<7:0>(v16221))
  t969 = (0x28 * extract<7:0>(v16221))
  t970 = (0x29 * extract<7:0>(v16221))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140222624: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141f9d6ef: mov rbp, rsp
    rbp = v2783;

    // 0x141f9d6f9: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141f9d704: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141f9d710: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141f9d728: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v2744;

    // 0x141f9d74f: mov r8, rdx
    r8 = v2885;

    // 0x141f9d752: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x141f9d761: mov rsi, rax
    rsi = v2891;

    // 0x141f9d767: mov rdx, rsi
    rdx = v2895;

    // 0x141f9d76a: mov r10, rsi
    r10 = v2895;

    // 0x141f9d794: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x141f9d7a0: imul rsi, r8
    rsi = v2917;

    // 0x141f9d7a4: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x141f9d7b3: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x141f9d7c2: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x141f9d7d1: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x141f9d7e0: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141f9d7ef: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;

    // 0x141f9d80f: mov rdx, rax
    rdx = v2891;

    // 0x141f9d822: imul rsi, r8
    rsi = v3081;

    // 0x141f9d847: mov rdx, rax
    rdx = v2891;

    // 0x141f9d85a: imul rsi, r8
    rsi = v3137;

    // 0x141f9d87b: mov rdx, rax
    rdx = v2891;

    // 0x141f9d88e: imul rsi, r8
    rsi = v3182;

    // 0x141f9d8af: mov rdx, rax
    rdx = v2891;

    // 0x141f9d8c2: imul r11, r8
    r11 = v3227;

    // 0x141f9d8da: mov rdx, rax
    rdx = v2891;

    // 0x141f9d8ed: imul r11, r8
    r11 = v3279;

    // 0x141f9d915: imul rdx, r8
    rdx = v3329;

    // 0x141f9d930: mov rax, r10
    rax = v2905;

    // 0x141f9d943: imul rcx, r8
    rcx = v3381;

    // 0x141f9d982: mov rax, r10
    rax = v2905;

    // 0x141f9d999: imul rcx, r8
    rcx = v3482;

    // 0x141f9d9c6: mov rax, r10
    rax = v2905;

    // 0x141f9d9d9: imul rcx, r8
    rcx = v3575;

    // 0x141f9da26: mov r10, rsi
    r10 = v3204;

    // 0x141f9dafd: mov r10, qword ptr [rbp - 0x40]
    r10 = v3204;

    // 0x141f9db18: mov r8, qword ptr [rbp - 0x118]
    r8 = v3159;

    // 0x141f9db2d: mov r8, qword ptr [rbp - 0x90]
    r8 = v3616;

    // 0x141f9dc16: mov rax, qword ptr [rbp - 0x118]
    rax = v3159;

    // 0x141f9dc20: mov r14, qword ptr [rbp - 0x40]
    r14 = v3204;

    // 0x141f9dc2b: mov rax, qword ptr [rbp - 0x90]
    rax = v3616;

    // 0x141f9dce6: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3239;

    // 0x141f9dd16: mov rdi, qword ptr [rbp - 0x128]
    rdi = v2857;

    // 0x141f9dd20: mov rax, qword ptr [rbp - 0x30]
    rax = v2905;

    // 0x141f9dd34: imul rcx, qword ptr [rbp - 0x60]
    rcx = v4841;

    // 0x141f9dd59: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v2997;

    // 0x141f9dd60: shr rcx, 2
    rcx = t1;

    // 0x141f9dd64: imul ecx, eax
    rcx = t2;

    // 0x141f9dd6a: and r8d, ecx
    r8 = t3;

    // 0x141f9dd6d: lea eax, [rsi + rcx]
    rax = t4;

    // 0x141f9dd70: mov r14, rcx
    r14 = v4914;

    // 0x141f9dd73: mov ecx, eax
    rcx = t4;

    // 0x141f9dd75: mov r13, r8
    r13 = v4921;

    // 0x141f9dd7c: sub eax, r8d
    rax = t5;

    // 0x141f9dd7f: sub eax, r8d
    rax = t6;

    // 0x141f9dd82: mov r8, rsi
    r8 = v4767;

    // 0x141f9dd8c: and ecx, edx
    rcx = t7;

    // 0x141f9dd93: mov edx, eax
    rdx = t6;

    // 0x141f9dd95: and edx, edi
    rdx = t8;

    // 0x141f9dd9c: add edx, edx
    rdx = t9;

    // 0x141f9dd9e: neg edx
    rdx = t10;

    // 0x141f9dda0: lea r9d, [rax + rdx]
    r9 = t11;

    // 0x141f9dda4: add r9d, 0x103
    r9 = t12;

    // 0x141f9ddab: lea r11d, [rax + rdi]
    r11 = t13;

    // 0x141f9ddaf: mov r10d, eax
    r10 = t6;

    // 0x141f9ddb7: and r10d, eax
    r10 = t14;

    // 0x141f9ddba: and r11d, eax
    r11 = t15;

    // 0x141f9ddbd: and r9d, eax
    r9 = t16;

    // 0x141f9ddc3: mov r15, r8
    r15 = v4966;

    // 0x141f9dddb: mov ebx, r14d
    rbx = t2;

    // 0x141f9dde5: shr ebx, 0xa
    rbx = t17;

    // 0x141f9dde8: add edx, ebx
    rdx = t18;

    // 0x141f9ddea: mov eax, r13d
    rax = t3;

    // 0x141f9dded: shr eax, 9
    rax = t19;

    // 0x141f9ddf6: seta r8b
    r8 = t20;

    // 0x141f9de00: seta sil
    rsi = t21;

    // 0x141f9de07: add edx, r8d
    rdx = t22;

    // 0x141f9de0a: mov ecx, edx
    rcx = t22;

    // 0x141f9de0c: and ecx, edi
    rcx = t23;

    // 0x141f9de0e: sub edx, eax
    rdx = t24;

    // 0x141f9de10: sub edx, esi
    rdx = t25;

    // 0x141f9de12: mov esi, edx
    rsi = t25;

    // 0x141f9de14: and esi, edi
    rsi = t26;

    // 0x141f9de23: setb dil
    rdi = t27;

    // 0x141f9de27: mov rsi, rdi
    rsi = v5245;

    // 0x141f9de2a: mov r10d, edx
    r10 = t25;

    // 0x141f9de2d: and r10d, 0x73
    r10 = t28;

    // 0x141f9de31: add r10d, r10d
    r10 = t29;

    // 0x141f9de3a: seta dil
    rdi = t30;

    // 0x141f9de41: lea r11d, [rdx + rsi]
    r11 = t31;

    // 0x141f9de45: add r11d, 0x73
    r11 = t32;

    // 0x141f9de49: mov r13d, r11d
    r13 = t32;

    // 0x141f9de4c: sub r11d, edi
    r11 = t33;

    // 0x141f9de4f: sub r11d, r10d
    r11 = t34;

    // 0x141f9de52: mov edi, r11d
    rdi = t34;

    // 0x141f9de55: shl r11d, 0xa
    r11 = t35;

    // 0x141f9de59: or r11d, r9d
    r11 = t36;

    // 0x141f9de69: and r13d, r9d
    r13 = t37;

    // 0x141f9de6c: and edi, r9d
    rdi = t38;

    // 0x141f9de80: mov r9d, r14d
    r9 = t2;

    // 0x141f9de83: shr r9d, 0x14
    r9 = t39;

    // 0x141f9de8b: add r15d, r9d
    r15 = t39;

    // 0x141f9de8e: mov rdi, qword ptr [rbp - 0x58]
    rdi = v4921;

    // 0x141f9de92: mov r9d, edi
    r9 = t3;

    // 0x141f9de95: shr r9d, 0x13
    r9 = t40;

    // 0x141f9de99: mov r14d, r9d
    r14 = t40;

    // 0x141f9dea7: seta r9b
    r9 = t41;

    // 0x141f9deb9: add ebx, r8d
    rbx = t42;

    // 0x141f9decc: lea edx, [rdx + rsi]
    rdx = t43;

    // 0x141f9decf: sete r11b
    r11 = t44;

    // 0x141f9deda: and r11d, r8d
    r11 = t45;

    // 0x141f9dedd: or r11d, r9d
    r11 = t46;

    // 0x141f9dee0: add r15d, r11d
    r15 = t47;

    // 0x141f9dee3: mov edi, r15d
    rdi = t47;

    // 0x141f9deec: and edi, r9d
    rdi = t48;

    // 0x141f9def2: sub r15d, r14d
    r15 = t49;

    // 0x141f9defd: sete dil
    rdi = t50;

    // 0x141f9df04: and edi, esi
    rdi = t51;

    // 0x141f9df08: mov ebx, r13d
    rbx = t37;

    // 0x141f9df0f: setb dl
    rdx = t52;

    // 0x141f9df15: or edi, edx
    rdi = t53;

    // 0x141f9df1d: seta sil
    rsi = t54;

    // 0x141f9df21: mov edx, esi
    rdx = t55;

    // 0x141f9df26: mov ecx, dword ptr [rbp - 0x38]
    rcx = t56;

    // 0x141f9df29: add eax, ecx
    rax = t57;

    // 0x141f9df2b: neg eax
    rax = t58;

    // 0x141f9df35: sete r13b
    r13 = t59;

    // 0x141f9df39: mov esi, r13d
    rsi = t60;

    // 0x141f9df3c: and esi, ecx
    rsi = t61;

    // 0x141f9df3e: or esi, edx
    rsi = t62;

    // 0x141f9df40: sub r15d, esi
    r15 = t63;

    // 0x141f9df43: mov r8d, r15d
    r8 = t63;

    // 0x141f9df46: and r8d, r9d
    r8 = t64;

    // 0x141f9df49: add edi, r15d
    rdi = t65;

    // 0x141f9df4c: add r15d, r15d
    r15 = t66;

    // 0x141f9df4f: and r15d, 0x1a4
    r15 = t67;

    // 0x141f9df5c: seta al
    rax = t68;

    // 0x141f9df5f: mov ecx, eax
    rcx = t69;

    // 0x141f9df67: mov edx, dword ptr [rbp - 0x68]
    rdx = t70;

    // 0x141f9df6a: mov eax, edx
    rax = t70;

    // 0x141f9df6c: or ax, r10w
    rax = t71;

    // 0x141f9df70: sete r14b
    r14 = t72;

    // 0x141f9df74: mov r10d, r14d
    r10 = t73;

    // 0x141f9df77: and r10d, edx
    r10 = t74;

    // 0x141f9df7a: or r10d, ecx
    r10 = t75;

    // 0x141f9df82: add eax, edi
    rax = t76;

    // 0x141f9df84: mov ebx, eax
    rbx = t76;

    // 0x141f9df86: sub eax, r15d
    rax = t77;

    // 0x141f9df89: sub eax, r10d
    rax = t78;

    // 0x141f9df8c: mov ecx, eax
    rcx = t78;

    // 0x141f9df8e: shl eax, 0x14
    rax = t79;

    // 0x141f9df97: mov r9d, dword ptr [rbp - 0x90]
    r9 = t36;

    // 0x141f9df9e: and r9d, r12d
    r9 = t80;

    // 0x141f9dfa1: or r9d, eax
    r9 = t81;

    // 0x141f9dfb0: and ebx, eax
    rbx = t82;

    // 0x141f9dfb2: and ecx, eax
    rcx = t83;

    // 0x141f9dfba: mov rax, qword ptr [rbp - 0xa8]
    rax = v4966;

    // 0x141f9dfc7: mov rax, qword ptr [rbp - 0xf8]
    rax = v4931;

    // 0x141f9dfce: mov ecx, eax
    rcx = t2;

    // 0x141f9dfd0: shr ecx, 0x1e
    rcx = t84;

    // 0x141f9dfd3: mov rax, qword ptr [rbp - 0x58]
    rax = v4921;

    // 0x141f9dfd7: shr eax, 0x1d
    rax = t85;

    // 0x141f9dfde: mov r9d, dword ptr [rbp - 0x1c]
    r9 = t48;

    // 0x141f9dfe7: seta r12b
    r12 = t86;

    // 0x141f9dfeb: mov edx, dword ptr [rbp - 0xc8]
    rdx = t87;

    // 0x141f9dff1: and dl, byte ptr [rbp - 0xd0]
    rdx = t88;

    // 0x141f9dff7: mov eax, dword ptr [rbp - 0xd8]
    rax = t89;

    // 0x141f9dffd: or al, dl
    rax = t90;

    // 0x141f9dfff: add r11d, dword ptr [rbp - 4]
    r11 = t91;

    // 0x141f9e00a: sete dl
    rdx = t92;

    // 0x141f9e00d: and dl, al
    rdx = t93;

    // 0x141f9e00f: or dl, r12b
    rdx = t94;

    // 0x141f9e019: mov r12d, ebx
    r12 = t82;

    // 0x141f9e01c: setb r11b
    r11 = t95;

    // 0x141f9e020: mov eax, dword ptr [rbp - 0x50]
    rax = t96;

    // 0x141f9e023: and al, byte ptr [rbp - 0xe0]
    rax = t97;

    // 0x141f9e029: mov ebx, dword ptr [rbp - 0x14]
    rbx = t98;

    // 0x141f9e02c: or bl, al
    rbx = t99;

    // 0x141f9e034: sete al
    rax = t100;

    // 0x141f9e037: and al, bl
    rax = t101;

    // 0x141f9e039: or al, r11b
    rax = t102;

    // 0x141f9e040: seta r9b
    r9 = t103;

    // 0x141f9e044: and r13b, byte ptr [rbp - 0x38]
    r13 = t104;

    // 0x141f9e048: mov r11d, dword ptr [rbp - 0x80]
    r11 = t105;

    // 0x141f9e04c: or r11b, r13b
    r11 = t106;

    // 0x141f9e04f: add esi, dword ptr [rbp - 0x10]
    rsi = t107;

    // 0x141f9e052: neg esi
    rsi = t108;

    // 0x141f9e05a: sete bl
    rbx = t109;

    // 0x141f9e05d: and bl, r11b
    rbx = t110;

    // 0x141f9e060: and r14b, byte ptr [rbp - 0x68]
    r14 = t111;

    // 0x141f9e064: mov r11d, dword ptr [rbp - 0x18]
    r11 = t112;

    // 0x141f9e068: or r11b, r14b
    r11 = t113;

    // 0x141f9e06b: or r10d, r15d
    r10 = t114;

    // 0x141f9e06e: or bl, r9b
    rbx = t115;

    // 0x141f9e071: shr r8d, 9
    r8 = t116;

    // 0x141f9e075: neg r10d
    r10 = t117;

    // 0x141f9e07f: sete sil
    rsi = t118;

    // 0x141f9e083: and sil, r11b
    rsi = t119;

    // 0x141f9e08e: seta dil
    rdi = t120;

    // 0x141f9e09c: mov r10, qword ptr [rbp - 0x28]
    r10 = v3291;

    // 0x141f9e0a4: add r8b, byte ptr [rbp - 0x58]
    r8 = t121;

    // 0x141f9e0a8: add cl, byte ptr [rbp - 0x78]
    rcx = t122;

    // 0x141f9e0ab: or dil, sil
    rdi = t123;

    // 0x141f9e0ae: add r8b, bl
    r8 = t124;

    // 0x141f9e0b1: add r8b, dil
    r8 = t125;

    // 0x141f9e0b4: add cl, dl
    rcx = t126;

    // 0x141f9e0b6: add cl, al
    rcx = t127;

    // 0x141f9e0b8: sub cl, r8b
    rcx = t128;

    // 0x141f9e0bb: add cl, 2
    rcx = t129;

    // 0x141f9e0be: movzx eax, cl
    rax = t130;

    // 0x141f9e0c1: shl eax, 0x1e
    rax = t131;

    // 0x141f9e0c4: mov ecx, dword ptr [rbp - 0x90]
    rcx = t81;

    // 0x141f9e0cf: and ecx, edx
    rcx = t132;

    // 0x141f9e0d1: or ecx, eax
    rcx = t133;

    // 0x141f9e0ea: mov rax, qword ptr [rbp - 0x30]
    rax = v2905;

    // 0x141f9e0fe: imul rcx, qword ptr [rbp - 0x60]
    rcx = v6369;

    // 0x141f9e114: mov rax, qword ptr [rbp - 0x48]
    rax = v3103;

    // 0x141f9e11e: mov rsi, rax
    rsi = v6410;

    // 0x141f9e124: mov r14, rdx
    r14 = v6412;

    // 0x141f9e179: mov r15, r9
    r15 = v6236;

    // 0x141f9e219: mov rax, qword ptr [rbp - 0x48]
    rax = v3103;

    // 0x141f9e23e: mov rdi, qword ptr [rbp - 0x38]
    rdi = v6412;

    // 0x141f9e2b3: mov rsi, rdi
    rsi = v7048;

    // 0x141f9e361: mov r10, qword ptr [rbp - 0x68]
    r10 = v6236;

    // 0x141f9e371: mov r10, qword ptr [rbp - 0x48]
    r10 = v3103;

    // 0x141f9e37c: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6412;

    // 0x141f9e417: mov rdi, qword ptr [rbp - 0x110]
    rdi = v3341;

    // 0x141f9e481: mov rax, qword ptr [rbp - 0x30]
    rax = v2905;

    // 0x141f9e495: imul rcx, qword ptr [rbp - 0x60]
    rcx = v7728;

    // 0x141f9e4a8: mov rsi, qword ptr [rbp - 0x98]
    rsi = v2935;

    // 0x141f9e4bc: mov rax, r8
    rax = v7569;

    // 0x141f9e4c4: mov r9, rax
    r9 = v7782;

    // 0x141f9e4ca: mov r10, rdx
    r10 = v7784;

    // 0x141f9e515: mov r12, r9
    r12 = v7799;

    // 0x141f9e525: mov r15, rsi
    r15 = v7776;

    // 0x141f9e5dc: mov r8, qword ptr [rbp - 0x28]
    r8 = v7784;

    // 0x141f9e6db: mov rax, qword ptr [rbp - 0x110]
    rax = v7799;

    // 0x141f9e6e9: mov rax, qword ptr [rbp - 0x98]
    rax = v7776;

    // 0x141f9e6f5: mov r13, qword ptr [rbp - 0x28]
    r13 = v7784;

    // 0x141f9e7b9: mov r12, qword ptr [rbp - 0x128]
    r12 = v2857;

    // 0x141f9e7c3: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2905;

    // 0x141f9e7d7: mov r15, qword ptr [rbp - 0x60]
    r15 = v2887;

    // 0x141f9e7db: imul rax, r15
    rax = v8990;

    // 0x141f9e82b: imul rdx, r8
    rdx = v9064;

    // 0x141f9e839: mov r9, qword ptr [rbp - 0x198]
    r9 = v2984;

    // 0x141f9e840: mov rcx, r9
    rcx = v9111;

    // 0x141f9e851: mov rax, rcx
    rax = v9115;

    // 0x141f9e857: mov rsi, rax
    rsi = v9126;

    // 0x141f9e889: add rax, rsi
    rax = v9131;

    // 0x141f9e898: mov r9, rax
    r9 = v9170;

    // 0x141f9e89e: add r9, r9
    r9 = v9190;

    // 0x141f9e8a1: lea r10, [rax + rsi]
    r10 = v9186;

    // 0x141f9e8a5: mov rdi, r10
    rdi = v9205;

    // 0x141f9e8a8: sub r10, r9
    r10 = v9205;

    // 0x141f9e8ab: mov r9, rax
    r9 = v9170;

    // 0x141f9e8de: mov rax, rdx
    rax = v9233;

    // 0x141f9e916: imul rdx, r8
    rdx = v9363;

    // 0x141f9e92e: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3103;

    // 0x141f9e932: mov rsi, rdx
    rsi = v9406;

    // 0x141f9e93c: mov rcx, rsi
    rcx = v9417;

    // 0x141f9e943: mov r10, rsi
    r10 = v9417;

    // 0x141f9e957: mov r9, rdx
    r9 = v9406;

    // 0x141f9e95a: mov r11, rdx
    r11 = v9406;

    // 0x141f9e964: mov rcx, r9
    rcx = v9459;

    // 0x141f9e96b: mov rdx, r9
    rdx = v9459;

    // 0x141f9e98d: mov rdi, r11
    rdi = v9450;

    // 0x141f9e997: mov rcx, rdi
    rcx = v9521;

    // 0x141f9e99e: mov rax, rdi
    rax = v9521;

    // 0x141f9e9bc: mov rdi, r11
    rdi = v9450;

    // 0x141f9e9c6: mov rcx, rdi
    rcx = v9579;

    // 0x141f9e9cd: mov r9, rdi
    r9 = v9579;

    // 0x141f9ea25: mov r9, r11
    r9 = v9450;

    // 0x141f9ea2f: mov rcx, r9
    rcx = v9699;

    // 0x141f9ea36: mov r10, r9
    r10 = v9699;

    // 0x141f9ea5c: mov r10, rdx
    r10 = v9763;

    // 0x141f9ea69: mov r14, qword ptr [rbp - 0xa0]
    r14 = v2954;

    // 0x141f9ea70: mov r9, r14
    r9 = v9769;

    // 0x141f9ea73: xor r9, rdi
    r9 = t134;

    // 0x141f9ea76: imul r9, rdi
    r9 = t135;

    // 0x141f9ea7a: mov rcx, r9
    rcx = v9780;

    // 0x141f9ea7d: shr rcx, 0x3c
    rcx = t136;

    // 0x141f9ea81: mov rdx, r9
    rdx = v9780;

    // 0x141f9ea84: shr rdx, 0x20
    rdx = t137;

    // 0x141f9ea88: shr rdx, cl
    rdx = t138;

    // 0x141f9ea8e: mov rbx, r10
    rbx = v9809;

    // 0x141f9ea98: xor rdx, r9
    rdx = t139;

    // 0x141f9ea9b: imul rdx, rdi
    rdx = t140;

    // 0x141f9eaa9: mov rdi, r14
    rdi = v9769;

    // 0x141f9eaac: xor rdi, rsi
    rdi = t141;

    // 0x141f9eaaf: imul rdi, rsi
    rdi = t142;

    // 0x141f9eab3: mov rcx, rdi
    rcx = v9851;

    // 0x141f9eab6: shr rcx, 0x3c
    rcx = t143;

    // 0x141f9eaba: mov r9, rdi
    r9 = v9851;

    // 0x141f9eabd: shr r9, 0x20
    r9 = t144;

    // 0x141f9eac1: shr r9, cl
    r9 = t145;

    // 0x141f9eac4: xor r9, rdi
    r9 = t146;

    // 0x141f9eac7: imul r9, rsi
    r9 = t147;

    // 0x141f9eacb: xor r9, rdx
    r9 = t148;

    // 0x141f9ead8: xor rsi, r9
    rsi = t149;

    // 0x141f9eae5: mov r10, r14
    r10 = v9769;

    // 0x141f9eae8: xor r10, r9
    r10 = t150;

    // 0x141f9eaeb: imul r10, r9
    r10 = t151;

    // 0x141f9eaef: mov rcx, r10
    rcx = v9918;

    // 0x141f9eaf2: shr rcx, 0x3c
    rcx = t152;

    // 0x141f9eaf6: mov rdi, r10
    rdi = v9918;

    // 0x141f9eaf9: shr rdi, 0x20
    rdi = t153;

    // 0x141f9eafd: shr rdi, cl
    rdi = t154;

    // 0x141f9eb00: xor rdi, r10
    rdi = t155;

    // 0x141f9eb03: imul rdi, r9
    rdi = t156;

    // 0x141f9eb07: xor rdi, rdx
    rdi = t157;

    // 0x141f9eb14: mov r10, r14
    r10 = v9769;

    // 0x141f9eb17: xor r10, r9
    r10 = t158;

    // 0x141f9eb1a: imul r10, r9
    r10 = t159;

    // 0x141f9eb1e: mov rcx, r10
    rcx = v9976;

    // 0x141f9eb21: shr rcx, 0x3c
    rcx = t160;

    // 0x141f9eb25: mov r11, r10
    r11 = v9976;

    // 0x141f9eb28: shr r11, 0x20
    r11 = t161;

    // 0x141f9eb2c: shr r11, cl
    r11 = t162;

    // 0x141f9eb39: xor rcx, rdi
    rcx = t163;

    // 0x141f9eb3c: or rcx, rsi
    rcx = t164;

    // 0x141f9eb3f: xor r11, r10
    r11 = t165;

    // 0x141f9eb42: imul r11, r9
    r11 = t166;

    // 0x141f9eb46: xor r11, rdx
    r11 = t167;

    // 0x141f9eb53: xor rdi, r11
    rdi = t168;

    // 0x141f9eb5d: mov r11, r15
    r11 = v8998;

    // 0x141f9eb74: sub rsi, rax
    rsi = v10074;

    // 0x141f9eb77: imul rsi, r9
    rsi = v10076;

    // 0x141f9eb7e: or rdi, rcx
    rdi = t169;

    // 0x141f9eb81: sete r9b
    r9 = t170;

    // 0x141f9eb85: mov rbx, r9
    rbx = v10102;

    // 0x141f9eb92: mov r9, r14
    r9 = v9769;

    // 0x141f9eb95: xor r9, rdi
    r9 = t171;

    // 0x141f9eb98: imul r9, rdi
    r9 = t172;

    // 0x141f9eb9c: mov rcx, r9
    rcx = v10117;

    // 0x141f9eb9f: shr rcx, 0x3c
    rcx = t173;

    // 0x141f9eba3: mov r10, r9
    r10 = v10117;

    // 0x141f9eba6: shr r10, 0x20
    r10 = t174;

    // 0x141f9ebaa: shr r10, cl
    r10 = t175;

    // 0x141f9ebad: and ebx, r11d
    rbx = t176;

    // 0x141f9ebb7: xor r10, r9
    r10 = t177;

    // 0x141f9ebba: imul r10, rdi
    r10 = t178;

    // 0x141f9ebbe: xor r10, rdx
    r10 = t179;

    // 0x141f9ebc1: add rsi, rax
    rsi = v10084;

    // 0x141f9ebc4: sub r10, rsi
    r10 = t180;

    // 0x141f9ebd1: add rax, r10
    rax = t181;

    // 0x141f9ebd4: imul rax, rbx
    rax = t182;

    // 0x141f9ebe7: mov r13, r12
    r13 = v8969;

    // 0x141f9ebed: mov r12, rdx
    r12 = v10232;

    // 0x141f9ebf0: add rax, rsi
    rax = t183;

    // 0x141f9ebfd: mov r15, qword ptr [rbp - 0xe8]
    r15 = v2831;

    // 0x141f9ec04: mov r9, r15
    r9 = v10246;

    // 0x141f9ec07: xor r9, rdx
    r9 = t184;

    // 0x141f9ec0a: imul r9, rdx
    r9 = t185;

    // 0x141f9ec0e: mov rcx, r9
    rcx = v10257;

    // 0x141f9ec11: shr rcx, 0x3c
    rcx = t186;

    // 0x141f9ec15: mov rdi, r9
    rdi = v10257;

    // 0x141f9ec18: shr rdi, 0x20
    rdi = t187;

    // 0x141f9ec1c: shr rdi, cl
    rdi = t188;

    // 0x141f9ec29: mov r11, r15
    r11 = v10246;

    // 0x141f9ec2c: xor r11, r10
    r11 = t189;

    // 0x141f9ec2f: imul r11, r10
    r11 = t190;

    // 0x141f9ec33: mov rcx, r11
    rcx = v10297;

    // 0x141f9ec36: shr rcx, 0x3c
    rcx = t191;

    // 0x141f9ec3a: mov rsi, r11
    rsi = v10297;

    // 0x141f9ec3d: shr rsi, 0x20
    rsi = t192;

    // 0x141f9ec41: shr rsi, cl
    rsi = t193;

    // 0x141f9ec44: xor rdi, r9
    rdi = t194;

    // 0x141f9ec47: imul rdi, rdx
    rdi = t195;

    // 0x141f9ec4b: xor rsi, r11
    rsi = t196;

    // 0x141f9ec4e: imul rsi, r10
    rsi = t197;

    // 0x141f9ec52: xor rdi, rsi
    rdi = t198;

    // 0x141f9ec5f: xor rdx, rdi
    rdx = t199;

    // 0x141f9ec6c: mov r9, r15
    r9 = v10246;

    // 0x141f9ec6f: xor r9, rdi
    r9 = t200;

    // 0x141f9ec72: imul r9, rdi
    r9 = t201;

    // 0x141f9ec76: mov rcx, r9
    rcx = v10375;

    // 0x141f9ec79: shr rcx, 0x3c
    rcx = t202;

    // 0x141f9ec7d: mov r10, r9
    r10 = v10375;

    // 0x141f9ec80: shr r10, 0x20
    r10 = t203;

    // 0x141f9ec84: shr r10, cl
    r10 = t204;

    // 0x141f9ec87: xor r10, r9
    r10 = t205;

    // 0x141f9ec8a: imul r10, rdi
    r10 = t206;

    // 0x141f9ec8e: xor r10, rsi
    r10 = t207;

    // 0x141f9ec9b: xor rdi, r10
    rdi = t208;

    // 0x141f9eca8: mov r10, r15
    r10 = v10246;

    // 0x141f9ecab: xor r10, r9
    r10 = t209;

    // 0x141f9ecae: imul r10, r9
    r10 = t210;

    // 0x141f9ecb2: mov rcx, r10
    rcx = v10442;

    // 0x141f9ecb5: shr rcx, 0x3c
    rcx = t211;

    // 0x141f9ecb9: mov r11, r10
    r11 = v10442;

    // 0x141f9ecbc: shr r11, 0x20
    r11 = t212;

    // 0x141f9ecc0: shr r11, cl
    r11 = t213;

    // 0x141f9ecc3: or rdi, rdx
    rdi = t214;

    // 0x141f9ecc6: xor r11, r10
    r11 = t215;

    // 0x141f9ecc9: imul r11, r9
    r11 = t216;

    // 0x141f9eccd: xor r11, rsi
    r11 = t217;

    // 0x141f9ecda: xor rcx, r11
    rcx = t218;

    // 0x141f9eced: sub rdx, rax
    rdx = t219;

    // 0x141f9ecfb: imul rdx, r9
    rdx = v10516;

    // 0x141f9ed01: or rcx, rdi
    rcx = t220;

    // 0x141f9ed04: sete bl
    rbx = t221;

    // 0x141f9ed07: and r12d, ebx
    r12 = t222;

    // 0x141f9ed1b: mov r9, r15
    r9 = v10246;

    // 0x141f9ed1e: xor r9, rdi
    r9 = t223;

    // 0x141f9ed21: imul r9, rdi
    r9 = t224;

    // 0x141f9ed25: mov rcx, r9
    rcx = v10587;

    // 0x141f9ed28: shr rcx, 0x3c
    rcx = t225;

    // 0x141f9ed2c: mov r10, r9
    r10 = v10587;

    // 0x141f9ed2f: shr r10, 0x20
    r10 = t226;

    // 0x141f9ed33: shr r10, cl
    r10 = t227;

    // 0x141f9ed36: xor r10, r9
    r10 = t228;

    // 0x141f9ed39: imul r10, rdi
    r10 = t229;

    // 0x141f9ed3d: xor r10, rsi
    r10 = t230;

    // 0x141f9ed47: mov rcx, r10
    rcx = v10627;

    // 0x141f9ed4a: sub rcx, rax
    rcx = t231;

    // 0x141f9ed4d: sub rcx, rdx
    rcx = t232;

    // 0x141f9ed5a: add rsi, rcx
    rsi = t233;

    // 0x141f9ed67: mov r15, qword ptr [rbp - 0x108]
    r15 = v2844;

    // 0x141f9ed6e: mov rdi, r15
    rdi = v10675;

    // 0x141f9ed78: mov rcx, rdi
    rcx = v10686;

    // 0x141f9ed7f: mov r9, rdi
    r9 = v10686;

    // 0x141f9ed96: mov rbx, r15
    rbx = v10675;

    // 0x141f9eda0: mov rcx, rbx
    rcx = v10733;

    // 0x141f9eda7: mov rdi, rbx
    rdi = v10733;

    // 0x141f9edc9: mov r11, r15
    r11 = v10675;

    // 0x141f9edd3: mov rcx, r11
    rcx = v10795;

    // 0x141f9edda: mov rbx, r11
    rbx = v10795;

    // 0x141f9ee15: mov r10, r15
    r10 = v10675;

    // 0x141f9ee1f: mov rcx, r10
    rcx = v10878;

    // 0x141f9ee26: mov rbx, r10
    rbx = v10878;

    // 0x141f9ee47: imul rsi, r12
    rsi = t234;

    // 0x141f9ee51: lea r9, [rdx + rsi]
    r9 = t235;

    // 0x141f9ee55: add r9, rax
    r9 = t236;

    // 0x141f9ee62: sub r10, r9
    r10 = t237;

    // 0x141f9ee6c: imul r10, rbx
    r10 = v10959;

    // 0x141f9ee78: mov r12, rbx
    r12 = v10998;

    // 0x141f9ee85: mov rbx, r15
    rbx = v10675;

    // 0x141f9ee8f: mov rcx, rbx
    rcx = v11013;

    // 0x141f9ee96: mov r15, rbx
    r15 = v11013;

    // 0x141f9eeb4: mov rcx, r15
    rcx = v11060;

    // 0x141f9eeb7: sub rcx, rax
    rcx = t238;

    // 0x141f9eeba: sub rcx, rdx
    rcx = t239;

    // 0x141f9eebd: sub rcx, rsi
    rcx = t240;

    // 0x141f9eec0: sub rcx, r10
    rcx = t241;

    // 0x141f9eec3: add r9, qword ptr [rbp - 0x140]
    r9 = t242;

    // 0x141f9eeca: add r9, r10
    r9 = t243;

    // 0x141f9eed7: add rax, r9
    rax = t244;

    // 0x141f9eee4: add rcx, rdx
    rcx = t245;

    // 0x141f9eef2: add rax, rcx
    rax = v11130;

    // 0x141f9ef04: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v2818;

    // 0x141f9ef0b: sub rcx, r14
    rcx = t246;

    // 0x141f9ef14: or rax, r12
    rax = v11042;

    // 0x141f9ef1b: add rax, r14
    rax = v9769;

    // 0x141f9ef25: mov rcx, qword ptr [rbp - 0x68]
    rcx = v6236;

    // 0x141f9ef2b: mov rax, qword ptr [rbp - 0x40]
    rax = v3204;

    // 0x141f9ef31: mov rdi, rdx
    rdi = v11248;

    // 0x141f9ef3c: mov r13, qword ptr [rbp - 0x48]
    r13 = v3103;

    // 0x141f9ef44: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4966;

    // 0x141f9ef4f: mov r12, qword ptr [rbp - 0x118]
    r12 = v3159;

    // 0x141f9ef56: mov r11, qword ptr [rbp - 0x110]
    r11 = v7799;

    // 0x141f9efbc: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4931;

    // 0x141f9efc3: lea edx, [rax + rcx]
    rdx = t247;

    // 0x141f9efc9: sub edx, r14d
    rdx = t248;

    // 0x141f9efe6: sub edx, r10d
    rdx = t248;

    // 0x141f9eff0: mov r10, r11
    r10 = v11280;

    // 0x141f9f002: sub edx, r8d
    rdx = t249;

    // 0x141f9f00c: mov rcx, qword ptr [rbp - 0x98]
    rcx = v7776;

    // 0x141f9f013: lea r14d, [rdx + rcx]
    r14 = t250;

    // 0x141f9f017: sub r14d, eax
    r14 = t250;

    // 0x141f9f01a: mov r15d, edx
    r15 = t249;

    // 0x141f9f01d: sub edx, eax
    rdx = t249;

    // 0x141f9f01f: mov ebx, edx
    rbx = t249;

    // 0x141f9f021: and edx, ecx
    rdx = t251;

    // 0x141f9f023: add edx, edx
    rdx = t252;

    // 0x141f9f025: mov eax, r14d
    rax = t250;

    // 0x141f9f028: sub eax, edx
    rax = t253;

    // 0x141f9f02a: mov ecx, eax
    rcx = t253;

    // 0x141f9f02c: and eax, 0xde2127
    rax = t254;

    // 0x141f9f031: add eax, eax
    rax = t255;

    // 0x141f9f033: neg edx
    rdx = t256;

    // 0x141f9f035: add edx, r14d
    rdx = t257;

    // 0x141f9f038: add edx, 0x2de2127
    rdx = t258;

    // 0x141f9f03e: mov esi, edx
    rsi = t258;

    // 0x141f9f040: sub edx, eax
    rdx = t259;

    // 0x141f9f054: mov r9, qword ptr [rbp - 0x68]
    r9 = v6236;

    // 0x141f9f067: mov rax, r12
    rax = v11278;

    // 0x141f9f078: mov r12, qword ptr [rbp - 0xa0]
    r12 = v11309;

    // 0x141f9f090: mov r12, qword ptr [rbp - 0x60]
    r12 = v11354;

    // 0x141f9f0a2: mov r12, qword ptr [rbp - 0x10]
    r12 = v11471;

    // 0x141f9f0b4: mov r12, qword ptr [rbp - 0x30]
    r12 = v11530;

    // 0x141f9f0cd: mov r8d, r14d
    r8 = t250;

    // 0x141f9f0d0: and r8d, r11d
    r8 = t260;

    // 0x141f9f0d7: and r15d, r11d
    r15 = t261;

    // 0x141f9f0e1: and ebx, r11d
    rbx = t262;

    // 0x141f9f0eb: and ecx, r11d
    rcx = t263;

    // 0x141f9f0f5: and esi, r11d
    rsi = t264;

    // 0x141f9f0fe: and edx, r11d
    rdx = t265;

    // 0x141f9f108: mov r14, r9
    r14 = v11729;

    // 0x141f9f12a: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4966;

    // 0x141f9f139: mov r8, qword ptr [rbp - 0x40]
    r8 = v3204;

    // 0x141f9f15d: mov rdi, rax
    rdi = v12154;

    // 0x141f9f167: mov rbx, qword ptr [rbp - 0x70]
    rbx = v11248;

    // 0x141f9f178: mov rax, r14
    rax = v12036;

    // 0x141f9f187: mov rdi, rbx
    rdi = v12171;

    // 0x141f9f18a: mov r10, qword ptr [rbp - 0xf8]
    r10 = v4931;

    // 0x141f9f191: shr r10d, 0x1a
    r10 = t266;

    // 0x141f9f1b2: mov r15, qword ptr [rbp - 0xa0]
    r15 = v11786;

    // 0x141f9f1cf: mov rcx, qword ptr [rbp - 0x98]
    rcx = v7776;

    // 0x141f9f1e2: mov rdx, qword ptr [rbp - 0x60]
    rdx = v11818;

    // 0x141f9f1fa: lea r11d, [r9 + r10]
    r11 = t266;

    // 0x141f9f1fe: add ecx, r11d
    rcx = t267;

    // 0x141f9f201: add ecx, esi
    rcx = t267;

    // 0x141f9f20c: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3103;

    // 0x141f9f21e: mov r12, rax
    r12 = v12196;

    // 0x141f9f258: mov r14, rax
    r14 = v12518;

    // 0x141f9f25f: sub ecx, esi
    rcx = t267;

    // 0x141f9f261: mov r10, rsi
    r10 = v12409;

    // 0x141f9f285: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4966;

    // 0x141f9f28f: mov r13, qword ptr [rbp - 0x60]
    r13 = v11818;

    // 0x141f9f297: mov rax, qword ptr [rbp - 0x190]
    rax = v12061;

    // 0x141f9f2b9: mov rax, r10
    rax = v12546;

    // 0x141f9f2d7: mov rdx, rsi
    rdx = v12697;

    // 0x141f9f318: mov rdi, qword ptr [rbp - 0x30]
    rdi = v11882;

    // 0x141f9f32a: mov r8, qword ptr [rbp - 0x40]
    r8 = v12099;

    // 0x141f9f335: mov r12, r8
    r12 = v12817;

    // 0x141f9f338: mov rdi, qword ptr [rbp - 0x118]
    rdi = v3159;

    // 0x141f9f342: mov r10, qword ptr [rbp - 0x10]
    r10 = v11850;

    // 0x141f9f34a: mov r13, qword ptr [rbp - 0x188]
    r13 = v12154;

    // 0x141f9f351: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v12300;

    // 0x141f9f35c: mov rbx, qword ptr [rbp - 0x70]
    rbx = v12171;

    // 0x141f9f37a: mov rax, qword ptr [rbp - 0xa0]
    rax = v12589;

    // 0x141f9f3b7: mov rdi, qword ptr [rbp - 0x28]
    rdi = v11912;

    // 0x141f9f3c1: seta al
    rax = t268;

    // 0x141f9f3d3: mov rsi, qword ptr [rbp - 0x78]
    rsi = v12119;

    // 0x141f9f3e1: mov rsi, qword ptr [rbp - 0x110]
    rsi = v7799;

    // 0x141f9f3eb: mov r13, qword ptr [rbp - 0x30]
    r13 = v11882;

    // 0x141f9f401: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v12546;

    // 0x141f9f412: mov r8, qword ptr [rbp - 0x50]
    r8 = v12518;

    // 0x141f9f419: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v12589;

    // 0x141f9f42d: mov rax, qword ptr [rbp - 0x48]
    rax = v12794;

    // 0x141f9f431: mov r12, qword ptr [rbp - 0x40]
    r12 = v12935;

    // 0x141f9f466: mov rsi, qword ptr [rbp - 0x130]
    rsi = v11963;

    // 0x141f9f470: seta al
    rax = t269;

    // 0x141f9f48a: mov rax, qword ptr [rbp - 0xf8]
    rax = v4931;

    // 0x141f9f491: shr eax, 0x19
    rax = t270;

    // 0x141f9f494: mov rsi, qword ptr [rbp - 0x28]
    rsi = v11912;

    // 0x141f9f4ae: mov r15, rdx
    r15 = v13133;

    // 0x141f9f4b4: mov r12, qword ptr [rbp - 0x100]
    r12 = v12697;

    // 0x141f9f4cb: mov r10, qword ptr [rbp - 0x40]
    r10 = v12935;

    // 0x141f9f4d5: mov rsi, qword ptr [rbp - 0x60]
    rsi = v13026;

    // 0x141f9f4d9: mov rbx, qword ptr [rbp - 0x30]
    rbx = v13182;

    // 0x141f9f4e8: mov rbx, qword ptr [rbp - 0x28]
    rbx = v13294;

    // 0x141f9f50c: add ecx, r13d
    rcx = t267;

    // 0x141f9f50f: mov r13, qword ptr [rbp - 0x50]
    r13 = v12518;

    // 0x141f9f513: sub ecx, r13d
    rcx = t267;

    // 0x141f9f516: mov r8, r15
    r8 = v13346;

    // 0x141f9f519: sub ecx, r8d
    rcx = t267;

    // 0x141f9f51c: sub ecx, r12d
    rcx = t267;

    // 0x141f9f51f: mov r15, r12
    r15 = v13356;

    // 0x141f9f522: add ecx, edi
    rcx = t267;

    // 0x141f9f526: sub ecx, dword ptr [rbp - 0x48]
    rcx = t267;

    // 0x141f9f529: sub ecx, r10d
    rcx = t267;

    // 0x141f9f52c: mov r9d, dword ptr [rbp - 0x10]
    r9 = t271;

    // 0x141f9f530: add ecx, r9d
    rcx = t272;

    // 0x141f9f533: sub ecx, esi
    rcx = t272;

    // 0x141f9f535: mov r10, qword ptr [rbp - 0x30]
    r10 = v13182;

    // 0x141f9f539: sub ecx, r10d
    rcx = t272;

    // 0x141f9f53c: add ecx, dword ptr [rbp - 0x118]
    rcx = t273;

    // 0x141f9f548: sub ecx, edi
    rcx = t273;

    // 0x141f9f54a: sub ecx, ebx
    rcx = t273;

    // 0x141f9f54c: mov eax, ecx
    rax = t273;

    // 0x141f9f554: and eax, r12d
    rax = t274;

    // 0x141f9f55c: mov r12, qword ptr [rbp - 0xc0]
    r12 = v11982;

    // 0x141f9f567: seta al
    rax = t275;

    // 0x141f9f56a: mov r12d, eax
    r12 = t276;

    // 0x141f9f570: add r11d, dword ptr [rbp - 0xe8]
    r11 = t266;

    // 0x141f9f577: sub r11d, dword ptr [rbp - 0xf0]
    r11 = t266;

    // 0x141f9f57e: add r11d, dword ptr [rbp - 8]
    r11 = t266;

    // 0x141f9f582: sub r11d, r13d
    r11 = t266;

    // 0x141f9f585: sub r11d, r8d
    r11 = t266;

    // 0x141f9f588: sub r11d, r15d
    r11 = t266;

    // 0x141f9f58b: add r11d, edx
    r11 = t266;

    // 0x141f9f591: sub r11d, dword ptr [rbp - 0x48]
    r11 = t266;

    // 0x141f9f595: sub r11d, dword ptr [rbp - 0x40]
    r11 = t266;

    // 0x141f9f599: add r11d, r9d
    r11 = t277;

    // 0x141f9f59c: sub r11d, esi
    r11 = t277;

    // 0x141f9f59f: sub r11d, r10d
    r11 = t277;

    // 0x141f9f5a2: mov rax, qword ptr [rbp - 0x98]
    rax = v7776;

    // 0x141f9f5ac: mov rsi, qword ptr [rbp - 0x130]
    rsi = v11963;

    // 0x141f9f5b3: shr esi, 0x19
    rsi = t278;

    // 0x141f9f5be: mov edi, r11d
    rdi = t277;

    // 0x141f9f5c1: sub r11d, ebx
    r11 = t277;

    // 0x141f9f5c4: lea esi, [rsi + r11*2]
    rsi = t279;

    // 0x141f9f5c8: and esi, eax
    rsi = t280;

    // 0x141f9f5cf: and edi, eax
    rdi = t281;

    // 0x141f9f5d7: mov edx, r11d
    rdx = t277;

    // 0x141f9f5da: and edx, eax
    rdx = t282;

    // 0x141f9f5e2: add esi, r12d
    rsi = t283;

    // 0x141f9f5e8: sub ecx, esi
    rcx = t284;

    // 0x141f9f5ea: mov edx, ecx
    rdx = t284;

    // 0x141f9f5ec: and edx, eax
    rdx = t285;

    // 0x141f9f5f1: mov r10, qword ptr [rbp - 0xc0]
    r10 = v11982;

    // 0x141f9f5f8: mov edx, dword ptr [rbp - 0x174]
    rdx = t264;

    // 0x141f9f601: mov eax, ecx
    rax = t284;

    // 0x141f9f603: adc eax, 0x1d
    rax = t286;

    // 0x141f9f608: mov r8, qword ptr [rbp - 0x88]
    r8 = v12016;

    // 0x141f9f612: seta sil
    rsi = t287;

    // 0x141f9f616: mov ebx, esi
    rbx = t288;

    // 0x141f9f628: mov rsi, qword ptr [rbp - 0x248]
    rsi = v3401;

    // 0x141f9f62f: mov rdi, qword ptr [rbp - 0x240]
    rdi = v3431;

    // 0x141f9f63a: mov rdx, r10
    rdx = v13865;

    // 0x141f9f63d: shr edx, 0x19
    rdx = t289;

    // 0x141f9f640: lea esi, [rdx + rcx*2]
    rsi = t290;

    // 0x141f9f643: and esi, 0x3b
    rsi = t291;

    // 0x141f9f64c: mov ecx, eax
    rcx = t286;

    // 0x141f9f653: and ecx, edx
    rcx = t292;

    // 0x141f9f658: sub eax, ebx
    rax = t293;

    // 0x141f9f65a: sub eax, esi
    rax = t294;

    // 0x141f9f65c: and edx, eax
    rdx = t295;

    // 0x141f9f664: shl rax, 0x1a
    rax = t296;

    // 0x141f9f668: or r8, rax
    r8 = t297;

    // 0x141f9f68a: mov rdx, qword ptr [rbp - 0x250]
    rdx = v3524;

    // 0x141f9f6ee: mov rdx, qword ptr [rbp - 0x258]
    rdx = v3595;

    // 0x141f9f701: mov rdx, qword ptr [rbp - 0x70]
    rdx = v12171;

    // 0x141f9f774: mov r9, qword ptr [rbp - 0x1a8]
    r9 = v12914;

    // 0x141f9f7d2: mov rdx, qword ptr [rbp - 0x238]
    rdx = v4861;

    // 0x141f9f7d9: mov esi, dword ptr [rbp - 0x90]
    rsi = t133;

    // 0x141f9f80f: mov rdx, qword ptr [rbp - 0x230]
    rdx = v6389;

    // 0x141f9f833: mov rcx, qword ptr [rbp - 0x1c0]
    rcx = v12235;

    // 0x141f9f83a: mov edx, dword ptr [rbp - 0x10]
    rdx = t298;

    // 0x141f9f83d: add ecx, edx
    rcx = t299;

    // 0x141f9f83f: sete al
    rax = t300;

    // 0x141f9f842: and eax, edx
    rax = t301;

    // 0x141f9f84d: mov r14d, dword ptr [rbp - 0x148]
    r14 = t281;

    // 0x141f9f857: seta r13b
    r13 = t302;

    // 0x141f9f85b: or r13d, eax
    r13 = t303;

    // 0x141f9f870: mov rdx, qword ptr [rbp - 0x228]
    rdx = v7748;

    // 0x141f9f894: mov rcx, qword ptr [rbp - 0x1c8]
    rcx = v12329;

    // 0x141f9f89b: mov edx, dword ptr [rbp - 0x118]
    rdx = t304;

    // 0x141f9f8a1: add ecx, edx
    rcx = t305;

    // 0x141f9f8a3: sete al
    rax = t306;

    // 0x141f9f8a6: and eax, edx
    rax = t307;

    // 0x141f9f8ab: mov r9d, dword ptr [rbp - 0x28]
    r9 = t274;

    // 0x141f9f8af: mov ecx, dword ptr [rbp - 0x14c]
    rcx = t282;

    // 0x141f9f8b8: seta r11b
    r11 = t308;

    // 0x141f9f8bc: or r11d, eax
    r11 = t309;

    // 0x141f9f8d1: mov rdx, qword ptr [rbp - 0x210]
    rdx = v9092;

    // 0x141f9f8d8: mov rsi, qword ptr [rbp - 0x200]
    rsi = v9385;

    // 0x141f9f8fe: seta dl
    rdx = t310;

    // 0x141f9f907: sete al
    rax = t311;

    // 0x141f9f90a: and eax, dword ptr [rbp - 0x14]
    rax = t312;

    // 0x141f9f90d: or eax, edx
    rax = t313;

    // 0x141f9f911: mov ecx, dword ptr [rbp - 0x130]
    rcx = t314;

    // 0x141f9f91d: sete dl
    rdx = t315;

    // 0x141f9f920: and edx, ecx
    rdx = t316;

    // 0x141f9f924: mov r9d, dword ptr [rbp - 0x50]
    r9 = t292;

    // 0x141f9f92f: seta cl
    rcx = t317;

    // 0x141f9f932: or ecx, edx
    rcx = t318;

    // 0x141f9f942: add ebx, eax
    rbx = t313;

    // 0x141f9f944: add ebx, ecx
    rbx = t319;

    // 0x141f9f955: add edi, r13d
    rdi = t303;

    // 0x141f9f95c: adc di, r11w
    rdi = t320;

    // 0x141f9f960: mov r9, qword ptr [rbp - 0x138]
    r9 = v2673;

    // 0x141f9f967: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v11163;

    // 0x141f9f971: mov rcx, qword ptr [rbp - 0x1d0]
    rcx = v11223;

    // 0x141f9f97c: sub edi, ebx
    rdi = t321;

    // 0x141f9f988: and rax, qword ptr [rbp - 0x88]
    rax = t322;

    // 0x141f9f98f: shl rdi, 0x34
    rdi = t323;

    // 0x141f9f993: or rdi, rax
    rdi = t324;

    // 0x141f9f9a0: mov r8, qword ptr [rbp - 0x198]
    r8 = v2984;

    // 0x141f9f9aa: or rcx, rax
    rcx = v15097;

    // 0x141f9f9b7: imul rdx, rcx
    rdx = t325;

    // 0x141f9f9bb: mov r10, qword ptr [rbp - 0x1e8]
    r10 = v10056;

    // 0x141f9f9c2: or r10, qword ptr [rbp - 0x1e0]
    r10 = t326;

    // 0x141f9f9d3: imul rax, rdi
    rax = t327;

    // 0x141f9f9d7: mov rcx, rdi
    rcx = v15111;

    // 0x141f9f9e4: imul rcx, rsi
    rcx = t328;

    // 0x141f9f9e8: add rdx, rax
    rdx = t329;

    // 0x141f9f9eb: mov r13, qword ptr [rbp - 0x1f0]
    r13 = v9809;

    // 0x141f9f9f6: add rcx, rdx
    rcx = v15161;

    // 0x141f9f9f9: sub rax, rdx
    rax = v15153;

    // 0x141f9f9fc: mov rdi, r8
    rdi = v15120;

    // 0x141f9f9ff: lea rdx, [rax + r8]
    rdx = v15187;

    // 0x141f9fa07: mov rsi, qword ptr [rbp - 0x218]
    rsi = v9335;

    // 0x141f9fa0e: add rsi, rax
    rsi = t330;

    // 0x141f9fa11: add rdi, rax
    rdi = v15187;

    // 0x141f9fa14: mov rax, rdi
    rax = v15213;

    // 0x141f9fa17: mov r15, qword ptr [rbp - 0x1d8]
    r15 = v10524;

    // 0x141f9fa1e: or r15, qword ptr [rbp - 0xe0]
    r15 = t331;

    // 0x141f9fa25: mov rdi, r15
    rdi = v15225;

    // 0x141f9fa28: or rdi, r10
    rdi = t332;

    // 0x141f9fa2f: imul rdx, rdi
    rdx = t333;

    // 0x141f9fa33: add rcx, rdx
    rcx = t334;

    // 0x141f9fa36: sub rsi, rdx
    rsi = t335;

    // 0x141f9fa39: sub rax, rdx
    rax = t336;

    // 0x141f9fa3c: mov rdx, qword ptr [rbp - 0x80]
    rdx = v10967;

    // 0x141f9fa40: imul rsi, rdx
    rsi = v15264;

    // 0x141f9fa44: add rcx, rsi
    rcx = t337;

    // 0x141f9fa47: sub rax, rsi
    rax = t338;

    // 0x141f9fa52: add rax, rcx
    rax = v15286;

    // 0x141f9fa66: mov rax, qword ptr [rbp - 0x128]
    rax = v2857;

    // 0x141f9fa9d: mov rax, qword ptr [rbp - 0x1a0]
    rax = v2997;

    // 0x141f9faa4: mov rdi, rax
    rdi = v15393;

    // 0x141f9faa7: shr rdi, cl
    rdi = t339;

    // 0x141f9faaa: mov rcx, r13
    rcx = v15173;

    // 0x141f9fabb: imul r9, rdi
    r9 = t340;

    // 0x141f9fac9: imul rdi, rsi
    rdi = t341;

    // 0x141f9fadb: add r11, rdi
    r11 = v15418;

    // 0x141f9faec: add r14, r9
    r14 = v15412;

    // 0x141f9fb04: mov rsi, r13
    rsi = v15173;

    // 0x141f9fb0e: sub r8, rdi
    r8 = v15466;

    // 0x141f9fb2c: mov rbx, qword ptr [rbp - 0x260]
    rbx = v3036;

    // 0x141f9fb33: add rbx, r14
    rbx = t342;

    // 0x141f9fb36: imul rbx, r10
    rbx = t343;

    // 0x141f9fb44: add r9, r8
    r9 = v15512;

    // 0x141f9fb47: imul r9, r10
    r9 = t344;

    // 0x141f9fb4b: imul rcx, r15
    rcx = t345;

    // 0x141f9fb56: sub r8, r9
    r8 = t346;

    // 0x141f9fb63: add r10, r8
    r10 = t347;

    // 0x141f9fb66: imul r10, r15
    r10 = t348;

    // 0x141f9fb6a: or r15, rdx
    r15 = t349;

    // 0x141f9fb6d: lea r12, [r14 + rax]
    r12 = t350;

    // 0x141f9fb71: sub r12, rbx
    r12 = t351;

    // 0x141f9fb74: imul r12, r15
    r12 = t352;

    // 0x141f9fb82: imul rax, rcx
    rax = t353;

    // 0x141f9fb86: add rax, r14
    rax = t354;

    // 0x141f9fb89: sub rax, rbx
    rax = t355;

    // 0x141f9fb8c: add rbx, r11
    rbx = t356;

    // 0x141f9fb8f: sub rax, r12
    rax = t357;

    // 0x141f9fb92: add rbx, r12
    rbx = t358;

    // 0x141f9fb95: mov r13, qword ptr [rbp - 0xd0]
    r13 = v11042;

    // 0x141f9fba0: add rbx, rax
    rbx = v15622;

    // 0x141f9fba3: mov rdx, qword ptr [rbp - 0x138]
    rdx = v2673;

    // 0x141f9fbc9: mov rax, qword ptr [rbp - 0x268]
    rax = v3010;

    // 0x141f9fbd0: imul r14, rax
    r14 = t359;

    // 0x141f9fbe6: add r15, r14
    r15 = v15667;

    // 0x141f9fc05: imul r12, rax
    r12 = t360;

    // 0x141f9fc09: imul rax, rbx
    rax = t361;

    // 0x141f9fc0d: add r12, r14
    r12 = v15699;

    // 0x141f9fc10: mov rsi, qword ptr [rbp - 0x40]
    rsi = v15234;

    // 0x141f9fc14: imul r12, rsi
    r12 = t362;

    // 0x141f9fc18: add r15, r12
    r15 = t363;

    // 0x141f9fc1b: sub r14, r12
    r14 = t364;

    // 0x141f9fc1e: mov rcx, qword ptr [rbp - 0x98]
    rcx = v15329;

    // 0x141f9fc25: add rax, rcx
    rax = t365;

    // 0x141f9fc32: add rbx, rax
    rbx = t366;

    // 0x141f9fc35: add rbx, r14
    rbx = t367;

    // 0x141f9fc38: mov r12, qword ptr [rbp - 0x80]
    r12 = v10967;

    // 0x141f9fc3c: imul rbx, r12
    rbx = v15757;

    // 0x141f9fc40: add r15, rbx
    r15 = t368;

    // 0x141f9fc43: sub r14, rbx
    r14 = t369;

    // 0x141f9fc4a: add r14, r15
    r14 = v15771;

    // 0x141f9fc5e: mov rax, qword ptr [rbp - 0x48]
    rax = v15349;

    // 0x141f9fc65: mov r15, qword ptr [rbp - 0x270]
    r15 = v3023;

    // 0x141f9fc6c: lea r14, [rbx + r15]
    r14 = t370;

    // 0x141f9fc70: imul r14, rsi
    r14 = t371;

    // 0x141f9fc74: add rax, r14
    rax = t372;

    // 0x141f9fc77: sub rcx, rax
    rcx = t373;

    // 0x141f9fc7a: mov rsi, rax
    rsi = v15830;

    // 0x141f9fc87: add rax, rcx
    rax = t374;

    // 0x141f9fc94: imul rdx, r15
    rdx = t375;

    // 0x141f9fc98: add rdx, rbx
    rdx = t376;

    // 0x141f9fc9b: imul rax, r12
    rax = v15850;

    // 0x141f9fc9f: mov r15, r12
    r15 = v15765;

    // 0x141f9fca2: sub rdx, rax
    rdx = t377;

    // 0x141f9fca5: sub rdx, r14
    rdx = t378;

    // 0x141f9fca8: add rax, rsi
    rax = t379;

    // 0x141f9fcb5: add rsi, rax
    rsi = t380;

    // 0x141f9fcbc: add rsi, rdx
    rsi = v15904;

    // 0x141f9fcbf: mov r12, qword ptr [rbp - 0x138]
    r12 = v2673;

    // 0x141f9fcce: mov rsi, qword ptr [rbp - 0x1f8]
    rsi = v11060;

    // 0x141f9fcd5: sub rsi, rdi
    rsi = v15937;

    // 0x141f9fcd8: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v15526;

    // 0x141f9fcdf: sub rsi, rcx
    rsi = t381;

    // 0x141f9fcec: add rsi, rax
    rsi = t382;

    // 0x141f9fcef: mov rdx, qword ptr [rbp - 0x140]
    rdx = v2805;

    // 0x141f9fcf6: add rdi, rdx
    rdi = v15967;

    // 0x141f9fcf9: add rdi, rcx
    rdi = t383;

    // 0x141f9fd06: add rax, rdi
    rax = t384;

    // 0x141f9fd0d: add rax, rsi
    rax = v15987;

    // 0x141f9fd22: add rax, qword ptr [rbp - 0x208]
    rax = t385;

    // 0x141f9fd29: imul rax, qword ptr [rbp - 0xe0]
    rax = t386;

    // 0x141f9fd31: mov rsi, qword ptr [rbp - 0x278]
    rsi = v2971;

    // 0x141f9fd48: add rcx, rax
    rcx = t387;

    // 0x141f9fd53: sub r8, r10
    r8 = t388;

    // 0x141f9fd60: add rax, r8
    rax = t389;

    // 0x141f9fd63: imul rax, r15
    rax = v16081;

    // 0x141f9fd67: sub r8, rax
    r8 = t390;

    // 0x141f9fd6e: add r11, rsi
    r11 = v16032;

    // 0x141f9fd71: add r11, r9
    r11 = t391;

    // 0x141f9fd74: add r11, r10
    r11 = t392;

    // 0x141f9fd77: add r11, rax
    r11 = t393;

    // 0x141f9fd7a: add r11, r8
    r11 = v16129;

    // 0x141f9fd87: add rax, r11
    rax = t394;

    // 0x141f9fd8a: add rax, qword ptr [rbp - 0xd8]
    rax = t395;

    // 0x141f9fd98: pop rbp
    rbp = v2057;

    // 0x14044cd30: mov rsp, r12
    rsp = v15924;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v15073;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v15306;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v15636;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v15791;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v15916;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14044cd40: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t396;
    *(uint8_t*)0x7fff001fee4e = t397;
    *(uint8_t*)0x7fff001fee4d = t398;
    *(uint8_t*)0x7fff001fee4c = t399;
    *(uint8_t*)0x7fff001fee4b = t400;
    *(uint8_t*)0x7fff001fee4a = t401;
    *(uint8_t*)0x7fff001fee49 = t402;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint8_t*)0x7fff001fee58 = 0x0;
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint8_t*)0x7fff001fee68 = 0x0;
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t403;
    *(uint8_t*)0x7fff001fee76 = t404;
    *(uint8_t*)0x7fff001fee75 = t405;
    *(uint8_t*)0x7fff001fee74 = t406;
    *(uint8_t*)0x7fff001fee73 = t407;
    *(uint8_t*)0x7fff001fee72 = t408;
    *(uint8_t*)0x7fff001fee71 = t409;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint8_t*)0x7fff001fee80 = 0x0;
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t410;
    *(uint8_t*)0x7fff001fee96 = t411;
    *(uint8_t*)0x7fff001fee95 = t412;
    *(uint8_t*)0x7fff001fee94 = t413;
    *(uint8_t*)0x7fff001fee93 = t414;
    *(uint8_t*)0x7fff001fee92 = t415;
    *(uint8_t*)0x7fff001fee91 = t416;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint8_t*)0x7fff001feea0 = 0x0;
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint8_t*)0x7fff001feeb0 = 0x0;
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint8_t*)0x7fff001feec0 = 0x0;
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t417;
    *(uint8_t*)0x7fff001feece = t418;
    *(uint8_t*)0x7fff001feecd = t419;
    *(uint8_t*)0x7fff001feecc = t420;
    *(uint8_t*)0x7fff001feecb = t421;
    *(uint8_t*)0x7fff001feeca = t422;
    *(uint8_t*)0x7fff001feec9 = t423;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint8_t*)0x7fff001feee0 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint8_t*)0x7fff001feef8 = 0x0;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t424;
    *(uint8_t*)0x7fff001fee26 = t425;
    *(uint8_t*)0x7fff001fee25 = t426;
    *(uint8_t*)0x7fff001fee24 = t427;
    *(uint8_t*)0x7fff001fee23 = t428;
    *(uint8_t*)0x7fff001fee22 = t429;
    *(uint8_t*)0x7fff001fee21 = t430;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint8_t*)0x7fff001fef10 = 0x0;
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint8_t*)0x7fff001fef20 = 0x0;
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t431;
    *(uint8_t*)0x7fff001fef2e = t432;
    *(uint8_t*)0x7fff001fef2d = t433;
    *(uint8_t*)0x7fff001fef2c = t434;
    *(uint8_t*)0x7fff001fef2b = t435;
    *(uint8_t*)0x7fff001fef2a = t436;
    *(uint8_t*)0x7fff001fef29 = t437;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t438;
    *(uint8_t*)0x7fff001fef3e = t439;
    *(uint8_t*)0x7fff001fef3d = t440;
    *(uint8_t*)0x7fff001fef3c = t441;
    *(uint8_t*)0x7fff001fef3b = t442;
    *(uint8_t*)0x7fff001fef3a = t443;
    *(uint8_t*)0x7fff001fef39 = t444;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t445;
    *(uint8_t*)0x7fff001fef46 = t446;
    *(uint8_t*)0x7fff001fef45 = t447;
    *(uint8_t*)0x7fff001fef44 = t448;
    *(uint8_t*)0x7fff001fef43 = t449;
    *(uint8_t*)0x7fff001fef42 = t450;
    *(uint8_t*)0x7fff001fef41 = t451;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint8_t*)0x7fff001fef58 = 0x0;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t452;
    *(uint8_t*)0x7fff001fef66 = t453;
    *(uint8_t*)0x7fff001fef65 = t454;
    *(uint8_t*)0x7fff001fef64 = t455;
    *(uint8_t*)0x7fff001fef63 = t456;
    *(uint8_t*)0x7fff001fef62 = t457;
    *(uint8_t*)0x7fff001fef61 = t458;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint8_t*)0x7fff001fef78 = 0x0;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint8_t*)0x7fff001fef88 = 0x0;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t459;
    *(uint8_t*)0x7fff001fef96 = t460;
    *(uint8_t*)0x7fff001fef95 = t461;
    *(uint8_t*)0x7fff001fef94 = t462;
    *(uint8_t*)0x7fff001fef93 = t463;
    *(uint8_t*)0x7fff001fef92 = t464;
    *(uint8_t*)0x7fff001fef91 = t465;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t466;
    *(uint8_t*)0x7fff001fef9e = t467;
    *(uint8_t*)0x7fff001fef9d = t468;
    *(uint8_t*)0x7fff001fef9c = t469;
    *(uint8_t*)0x7fff001fef9b = t470;
    *(uint8_t*)0x7fff001fef9a = t471;
    *(uint8_t*)0x7fff001fef99 = t472;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa8 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t473;
    *(uint8_t*)0x7fff001fefb6 = t474;
    *(uint8_t*)0x7fff001fefb5 = t475;
    *(uint8_t*)0x7fff001fefb4 = t476;
    *(uint8_t*)0x7fff001fefb3 = t477;
    *(uint8_t*)0x7fff001fefb2 = t478;
    *(uint8_t*)0x7fff001fefb1 = t479;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint8_t*)0x7fff001fefc0 = 0x0;
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint8_t*)0x7fff001fefd0 = 0x0;
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140493567: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140222635: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140222643: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x140222658: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x141f9d6ee: push rbp
    *(uint8_t*)0x7fff001fee37 = t452;
    *(uint8_t*)0x7fff001fee36 = t453;
    *(uint8_t*)0x7fff001fee35 = t454;
    *(uint8_t*)0x7fff001fee34 = t455;
    *(uint8_t*)0x7fff001fee33 = t456;
    *(uint8_t*)0x7fff001fee32 = t457;
    *(uint8_t*)0x7fff001fee31 = t458;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141f9d6fd: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0xcb;
    *(uint8_t*)0x7fff001fecf6 = 0x8f;
    *(uint8_t*)0x7fff001fecf5 = 0x63;
    *(uint8_t*)0x7fff001fecf4 = 0x1a;
    *(uint8_t*)0x7fff001fecf3 = 0xb3;
    *(uint8_t*)0x7fff001fecf2 = 0x92;
    *(uint8_t*)0x7fff001fecf1 = 0xc2;
    *(uint64_t*)0x7fff001fecf0 = v2805;

    // 0x141f9d709: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t480;
    *(uint8_t*)0x7fff001fed46 = t481;
    *(uint8_t*)0x7fff001fed45 = t482;
    *(uint8_t*)0x7fff001fed44 = t483;
    *(uint8_t*)0x7fff001fed43 = t484;
    *(uint8_t*)0x7fff001fed42 = t485;
    *(uint8_t*)0x7fff001fed41 = t486;
    *(uint64_t*)0x7fff001fed40 = v2818;

    // 0x141f9d715: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t487;
    *(uint8_t*)0x7fff001fed4e = t488;
    *(uint8_t*)0x7fff001fed4d = t489;
    *(uint8_t*)0x7fff001fed4c = t490;
    *(uint8_t*)0x7fff001fed4b = t491;
    *(uint8_t*)0x7fff001fed4a = t492;
    *(uint8_t*)0x7fff001fed49 = t493;
    *(uint64_t*)0x7fff001fed48 = v2831;

    // 0x141f9d721: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x60;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint64_t*)0x7fff001fed28 = v2844;

    // 0x141f9d749: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x81a36d45556831e2;

    // 0x141f9d78d: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v2935;

    // 0x141f9d799: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t494;
    *(uint8_t*)0x7fff001fed96 = t495;
    *(uint8_t*)0x7fff001fed95 = t496;
    *(uint8_t*)0x7fff001fed94 = t497;
    *(uint8_t*)0x7fff001fed93 = t498;
    *(uint8_t*)0x7fff001fed92 = t499;
    *(uint8_t*)0x7fff001fed91 = t500;
    *(uint64_t*)0x7fff001fed90 = v2954;

    // 0x141f9d7ac: mov qword ptr [rbp - 0x278], rcx
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x1;
    *(uint8_t*)0x7fff001febbb = 0x40;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x3d;
    *(uint64_t*)0x7fff001febb8 = v2971;

    // 0x141f9d7bb: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v2984;

    // 0x141f9d7ca: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = t501;
    *(uint8_t*)0x7fff001fec96 = t502;
    *(uint8_t*)0x7fff001fec95 = t503;
    *(uint8_t*)0x7fff001fec94 = t504;
    *(uint8_t*)0x7fff001fec93 = t505;
    *(uint8_t*)0x7fff001fec92 = t506;
    *(uint8_t*)0x7fff001fec91 = t507;
    *(uint64_t*)0x7fff001fec90 = v2997;

    // 0x141f9d7d9: mov qword ptr [rbp - 0x268], rcx
    *(uint8_t*)0x7fff001febcf = t508;
    *(uint8_t*)0x7fff001febce = t509;
    *(uint8_t*)0x7fff001febcd = t510;
    *(uint8_t*)0x7fff001febcc = t511;
    *(uint8_t*)0x7fff001febcb = t512;
    *(uint8_t*)0x7fff001febca = t513;
    *(uint8_t*)0x7fff001febc9 = t514;
    *(uint64_t*)0x7fff001febc8 = v3010;

    // 0x141f9d7e8: mov qword ptr [rbp - 0x270], rcx
    *(uint8_t*)0x7fff001febc7 = t515;
    *(uint8_t*)0x7fff001febc6 = t516;
    *(uint8_t*)0x7fff001febc5 = t517;
    *(uint8_t*)0x7fff001febc4 = t518;
    *(uint8_t*)0x7fff001febc3 = t519;
    *(uint8_t*)0x7fff001febc2 = t520;
    *(uint8_t*)0x7fff001febc1 = t521;
    *(uint64_t*)0x7fff001febc0 = v3023;

    // 0x141f9d7f7: mov qword ptr [rbp - 0x260], rcx
    *(uint8_t*)0x7fff001febd7 = 0xde;
    *(uint8_t*)0x7fff001febd6 = 0x36;
    *(uint8_t*)0x7fff001febd5 = 0xae;
    *(uint8_t*)0x7fff001febd4 = 0xa0;
    *(uint8_t*)0x7fff001febd3 = 0xa1;
    *(uint8_t*)0x7fff001febd2 = 0x55;
    *(uint8_t*)0x7fff001febd1 = 0x34;
    *(uint64_t*)0x7fff001febd0 = v3036;

    // 0x141f9d7fe: mov qword ptr [rsi + rdx], rdi
    *(uint64_t*)0x7fff001febb0 = v2844;

    // 0x141f9d836: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3103;

    // 0x141f9d8c9: mov qword ptr [rbp - 0x68], r11
    *(uint64_t*)0x7fff001fedc8 = v3239;

    // 0x141f9d8f4: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v3291;

    // 0x141f9d91c: mov qword ptr [rbp - 0x110], rdx
    *(uint64_t*)0x7fff001fed20 = v3341;

    // 0x141f9d94d: mov qword ptr [rbp - 0x248], rdx
    *(uint8_t*)0x7fff001febef = 0x6c;
    *(uint8_t*)0x7fff001febee = 0x2b;
    *(uint8_t*)0x7fff001febed = 0x82;
    *(uint8_t*)0x7fff001febec = 0x80;
    *(uint8_t*)0x7fff001febeb = 0xb7;
    *(uint8_t*)0x7fff001febea = 0xc5;
    *(uint8_t*)0x7fff001febe9 = 0x9;
    *(uint64_t*)0x7fff001febe8 = v3401;

    // 0x141f9d96e: mov qword ptr [rbp - 0x240], rcx
    *(uint8_t*)0x7fff001febf7 = 0xd5;
    *(uint8_t*)0x7fff001febf6 = 0xa5;
    *(uint8_t*)0x7fff001febf5 = 0x1c;
    *(uint8_t*)0x7fff001febf4 = 0xa2;
    *(uint8_t*)0x7fff001febf3 = 0xe8;
    *(uint8_t*)0x7fff001febf2 = 0xeb;
    *(uint8_t*)0x7fff001febf1 = 0x8d;
    *(uint64_t*)0x7fff001febf0 = v3431;

    // 0x141f9d985: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v2905;

    // 0x141f9d99d: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v2887;

    // 0x141f9d9a4: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v2889;

    // 0x141f9d9ab: mov qword ptr [rbp - 0x250], rdx
    *(uint8_t*)0x7fff001febe7 = 0xa7;
    *(uint8_t*)0x7fff001febe6 = 0xd4;
    *(uint8_t*)0x7fff001febe5 = 0x59;
    *(uint8_t*)0x7fff001febe4 = 0x7b;
    *(uint8_t*)0x7fff001febe3 = 0xad;
    *(uint8_t*)0x7fff001febe2 = 0xa5;
    *(uint8_t*)0x7fff001febe1 = 0x92;
    *(uint64_t*)0x7fff001febe0 = v3524;

    // 0x141f9d9bf: mov qword ptr [rbp - 0x128], rbx
    *(uint8_t*)0x7fff001fed0f = 0xf9;
    *(uint8_t*)0x7fff001fed0e = 0x27;
    *(uint8_t*)0x7fff001fed0d = 0x97;
    *(uint8_t*)0x7fff001fed0c = 0x46;
    *(uint8_t*)0x7fff001fed0b = 0x5;
    *(uint8_t*)0x7fff001fed0a = 0x6f;
    *(uint8_t*)0x7fff001fed09 = 0x5;
    *(uint64_t*)0x7fff001fed08 = v2857;

    // 0x141f9d9e3: mov qword ptr [rbp - 0x258], rdx
    *(uint8_t*)0x7fff001febdf = 0x5e;
    *(uint8_t*)0x7fff001febde = 0x45;
    *(uint8_t*)0x7fff001febdd = 0xd8;
    *(uint8_t*)0x7fff001febdc = 0x80;
    *(uint8_t*)0x7fff001febdb = 0x9f;
    *(uint8_t*)0x7fff001febda = 0xb3;
    *(uint8_t*)0x7fff001febd9 = 0xce;
    *(uint64_t*)0x7fff001febd8 = v3595;

    // 0x141f9d9f4: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3159;

    // 0x141f9d9fe: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3616;

    // 0x141f9da19: mov dword ptr [rbp - 0x17c], ecx
    *(uint8_t*)0x7fff001fecb7 = 0xad;
    *(uint8_t*)0x7fff001fecb6 = 0xbd;
    *(uint8_t*)0x7fff001fecb5 = 0xc8;
    *(uint8_t*)0x7fff001fecb4 = 0xb1;
    *(uint32_t*)0x7fff001fecb4 = 0xadbdc8b1;

    // 0x141f9da29: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v3204;

    // 0x141f9da7e: cmp cx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f9da87: cmp r9w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f9daa8: cmp si, r9w
    *(bytes<0>*)<sym> = 0x368;

    // 0x141f9dac4: cmp r8w, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f9db3c: mov qword ptr [rbp - 0x138], r12
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x7f;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x1f;
    *(uint8_t*)0x7fff001fecf9 = 0xee;
    *(uint64_t*)0x7fff001fecf8 = v2673;

    // 0x141f9db46: cmp bx, cx
    *(bytes<0>*)<sym> = 0xffff;

    // 0x141f9db5b: test edx, 0x3ff
    *(bytes<0>*)<sym> = 0x1;

    // 0x141f9db7d: cmp r13w, cx
    *(bytes<0>*)<sym> = 0xfffe;

    // 0x141f9db90: test r11d, 0x3ff
    *(bytes<0>*)<sym> = 0x3fe;

    // 0x141f9dbb0: cmp si, r13w
    *(bytes<0>*)<sym> = 0x1a0;

    // 0x141f9dbc6: cmp r9w, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f9dbd8: test eax, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f9dc50: cmp word ptr [rbp - 0xf8], cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f9dc6c: test edx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f9dc81: cmp r14w, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f9dc96: test r11d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f9dcb9: cmp r15w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f9dcd5: cmp di, r14w
    *(bytes<0>*)<sym> = 0x215;

    // 0x141f9dd40: mov qword ptr [rbp - 0x238], rdx
    *(uint8_t*)0x7fff001febff = 0x66;
    *(uint8_t*)0x7fff001febfe = 0x11;
    *(uint8_t*)0x7fff001febfd = 0x50;
    *(uint8_t*)0x7fff001febfc = 0x1a;
    *(uint8_t*)0x7fff001febfb = 0xac;
    *(uint8_t*)0x7fff001febfa = 0x5e;
    *(uint8_t*)0x7fff001febf9 = 0x16;
    *(uint64_t*)0x7fff001febf8 = v4861;

    // 0x141f9dd64: imul ecx, eax
    *(bytes<0>*)<sym> = t522;

    // 0x141f9dd6a: and r8d, ecx
    *(bytes<0>*)<sym> = t523;

    // 0x141f9dd6d: lea eax, [rsi + rcx]
    *(bytes<0>*)<sym> = t524;

    // 0x141f9dd78: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t525;
    *(uint8_t*)0x7fff001fedde = t526;
    *(uint8_t*)0x7fff001feddd = t527;
    *(uint8_t*)0x7fff001feddc = t528;
    *(uint8_t*)0x7fff001feddb = t529;
    *(uint8_t*)0x7fff001fedda = t530;
    *(uint8_t*)0x7fff001fedd9 = t531;
    *(uint64_t*)0x7fff001fedd8 = v4921;

    // 0x141f9dd7c: sub eax, r8d
    *(bytes<0>*)<sym> = t532;

    // 0x141f9dd7f: sub eax, r8d
    *(bytes<0>*)<sym> = t533;

    // 0x141f9dd8c: and ecx, edx
    *(bytes<0>*)<sym> = t534;

    // 0x141f9dd95: and edx, edi
    *(bytes<0>*)<sym> = t535;

    // 0x141f9dd9c: add edx, edx
    *(bytes<0>*)<sym> = t536;

    // 0x141f9dd9e: neg edx
    *(bytes<0>*)<sym> = t537;

    // 0x141f9dda0: lea r9d, [rax + rdx]
    *(bytes<0>*)<sym> = t538;

    // 0x141f9dda4: add r9d, 0x103
    *(bytes<0>*)<sym> = t539;

    // 0x141f9ddab: lea r11d, [rax + rdi]
    *(bytes<0>*)<sym> = t540;

    // 0x141f9ddb7: and r10d, eax
    *(bytes<0>*)<sym> = t541;

    // 0x141f9ddba: and r11d, eax
    *(bytes<0>*)<sym> = t542;

    // 0x141f9ddbd: and r9d, eax
    *(bytes<0>*)<sym> = t543;

    // 0x141f9ddc6: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4966;

    // 0x141f9ddde: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = t544;
    *(uint8_t*)0x7fff001fed3e = t545;
    *(uint8_t*)0x7fff001fed3d = t546;
    *(uint8_t*)0x7fff001fed3c = t547;
    *(uint8_t*)0x7fff001fed3b = t548;
    *(uint8_t*)0x7fff001fed3a = t549;
    *(uint8_t*)0x7fff001fed39 = t550;
    *(uint64_t*)0x7fff001fed38 = v4931;

    // 0x141f9dde5: shr ebx, 0xa
    *(bytes<0>*)<sym> = t551;

    // 0x141f9dde8: add edx, ebx
    *(bytes<0>*)<sym> = t552;

    // 0x141f9dded: shr eax, 9
    *(bytes<0>*)<sym> = t553;

    // 0x141f9ddf3: cmp si, cx
    *(bytes<0>*)<sym> = t554;

    // 0x141f9ddfc: cmp r10w, cx
    *(bytes<0>*)<sym> = t555;

    // 0x141f9de04: mov dword ptr [rbp - 0x38], esi
    *(uint32_t*)0x7fff001fedf8 = t556;

    // 0x141f9de07: add edx, r8d
    *(bytes<0>*)<sym> = t557;

    // 0x141f9de0c: and ecx, edi
    *(bytes<0>*)<sym> = t558;

    // 0x141f9de0e: sub edx, eax
    *(bytes<0>*)<sym> = t559;

    // 0x141f9de10: sub edx, esi
    *(bytes<0>*)<sym> = t560;

    // 0x141f9de14: and esi, edi
    *(bytes<0>*)<sym> = t561;

    // 0x141f9de16: mov dword ptr [rbp - 0x80], esi
    *(uint8_t*)0x7fff001fedb3 = t562;
    *(uint8_t*)0x7fff001fedb2 = t563;
    *(uint8_t*)0x7fff001fedb1 = t564;
    *(uint32_t*)0x7fff001fedb0 = v5213;

    // 0x141f9de20: cmp r11d, esi
    *(bytes<0>*)<sym> = t565;

    // 0x141f9de2d: and r10d, 0x73
    *(bytes<0>*)<sym> = t566;

    // 0x141f9de31: add r10d, r10d
    *(bytes<0>*)<sym> = t567;

    // 0x141f9de36: cmp r9w, r11w
    *(bytes<0>*)<sym> = t568;

    // 0x141f9de3e: mov dword ptr [rbp - 0x68], edi
    *(uint32_t*)0x7fff001fedc8 = t569;

    // 0x141f9de41: lea r11d, [rdx + rsi]
    *(bytes<0>*)<sym> = t570;

    // 0x141f9de45: add r11d, 0x73
    *(bytes<0>*)<sym> = t571;

    // 0x141f9de4c: sub r11d, edi
    *(bytes<0>*)<sym> = t572;

    // 0x141f9de4f: sub r11d, r10d
    *(bytes<0>*)<sym> = t573;

    // 0x141f9de55: shl r11d, 0xa
    *(bytes<0>*)<sym> = t574;

    // 0x141f9de59: or r11d, r9d
    *(bytes<0>*)<sym> = t575;

    // 0x141f9de5c: mov dword ptr [rbp - 0x90], r11d
    *(uint8_t*)0x7fff001feda3 = t576;
    *(uint8_t*)0x7fff001feda2 = t577;
    *(uint8_t*)0x7fff001feda1 = t578;
    *(uint32_t*)0x7fff001feda0 = v5334;

    // 0x141f9de69: and r13d, r9d
    *(bytes<0>*)<sym> = t579;

    // 0x141f9de6c: and edi, r9d
    *(bytes<0>*)<sym> = t580;

    // 0x141f9de6f: mov dword ptr [rbp - 0x78], edi
    *(uint8_t*)0x7fff001fedbb = t581;
    *(uint8_t*)0x7fff001fedba = t582;
    *(uint8_t*)0x7fff001fedb9 = t583;
    *(uint32_t*)0x7fff001fedb8 = v5359;

    // 0x141f9de83: shr r9d, 0x14
    *(bytes<0>*)<sym> = t584;

    // 0x141f9de87: mov dword ptr [rbp - 4], r9d
    *(uint8_t*)0x7fff001fee2f = t585;
    *(uint8_t*)0x7fff001fee2e = t586;
    *(uint8_t*)0x7fff001fee2d = t587;
    *(uint8_t*)0x7fff001fee2c = t588;
    *(uint32_t*)0x7fff001fee2c = v5399;

    // 0x141f9de95: shr r9d, 0x13
    *(bytes<0>*)<sym> = t589;

    // 0x141f9de9c: mov dword ptr [rbp - 0x10], r9d
    *(uint8_t*)0x7fff001fee23 = t590;
    *(uint8_t*)0x7fff001fee22 = t591;
    *(uint8_t*)0x7fff001fee21 = t592;
    *(uint32_t*)0x7fff001fee20 = v5426;

    // 0x141f9dea3: cmp r12w, cx
    *(bytes<0>*)<sym> = t593;

    // 0x141f9deab: mov dword ptr [rbp - 0xd8], r9d
    *(uint32_t*)0x7fff001fed58 = t594;

    // 0x141f9deb2: mov dword ptr [rbp - 0xd0], r8d
    *(uint32_t*)0x7fff001fed60 = t595;

    // 0x141f9deb9: add ebx, r8d
    *(bytes<0>*)<sym> = t596;

    // 0x141f9debf: test ebx, 0x3ff
    *(bytes<0>*)<sym> = t597;

    // 0x141f9dec5: mov qword ptr [rbp - 0xe0], rsi
    *(uint64_t*)0x7fff001fed50 = v5247;

    // 0x141f9decc: lea edx, [rdx + rsi]
    *(bytes<0>*)<sym> = t570;

    // 0x141f9ded3: mov dword ptr [rbp - 0xc8], r11d
    *(uint32_t*)0x7fff001fed68 = t598;

    // 0x141f9deda: and r11d, r8d
    *(bytes<0>*)<sym> = t599;

    // 0x141f9dedd: or r11d, r9d
    *(bytes<0>*)<sym> = t600;

    // 0x141f9dee0: add r15d, r11d
    *(bytes<0>*)<sym> = t601;

    // 0x141f9deec: and edi, r9d
    *(bytes<0>*)<sym> = t602;

    // 0x141f9deef: mov dword ptr [rbp - 0x1c], edi
    *(uint8_t*)0x7fff001fee17 = t603;
    *(uint8_t*)0x7fff001fee16 = t604;
    *(uint8_t*)0x7fff001fee15 = t605;
    *(uint8_t*)0x7fff001fee14 = t606;
    *(uint32_t*)0x7fff001fee14 = v5549;

    // 0x141f9def2: sub r15d, r14d
    *(bytes<0>*)<sym> = t607;

    // 0x141f9def7: test edx, 0x3ff
    *(bytes<0>*)<sym> = t608;

    // 0x141f9df01: mov dword ptr [rbp - 0x50], edi
    *(uint32_t*)0x7fff001fede0 = t609;

    // 0x141f9df04: and edi, esi
    *(bytes<0>*)<sym> = t610;

    // 0x141f9df0b: cmp bx, 0x73
    *(bytes<0>*)<sym> = t611;

    // 0x141f9df12: mov dword ptr [rbp - 0x14], edx
    *(uint8_t*)0x7fff001fee1c = t612;
    *(uint32_t*)0x7fff001fee1c = t613;

    // 0x141f9df15: or edi, edx
    *(bytes<0>*)<sym> = t614;

    // 0x141f9df19: cmp word ptr [rbp - 0x80], cx
    *(bytes<0>*)<sym> = t615;

    // 0x141f9df21: mov edx, esi
    *(bytes<0>*)<sym> = t616;

    // 0x141f9df23: mov dword ptr [rbp - 0x80], esi
    *(uint32_t*)0x7fff001fedb0 = t616;

    // 0x141f9df26: mov ecx, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t556;

    // 0x141f9df29: add eax, ecx
    *(bytes<0>*)<sym> = t617;

    // 0x141f9df2b: neg eax
    *(bytes<0>*)<sym> = t618;

    // 0x141f9df30: test eax, 0x3ff
    *(bytes<0>*)<sym> = t619;

    // 0x141f9df39: mov esi, r13d
    *(bytes<0>*)<sym> = t620;

    // 0x141f9df3c: and esi, ecx
    *(bytes<0>*)<sym> = t621;

    // 0x141f9df3e: or esi, edx
    *(bytes<0>*)<sym> = t622;

    // 0x141f9df40: sub r15d, esi
    *(bytes<0>*)<sym> = t623;

    // 0x141f9df46: and r8d, r9d
    *(bytes<0>*)<sym> = t624;

    // 0x141f9df49: add edi, r15d
    *(bytes<0>*)<sym> = t625;

    // 0x141f9df4c: add r15d, r15d
    *(bytes<0>*)<sym> = t626;

    // 0x141f9df4f: and r15d, 0x1a4
    *(bytes<0>*)<sym> = t627;

    // 0x141f9df58: cmp word ptr [rbp - 0x78], bx
    *(bytes<0>*)<sym> = t628;

    // 0x141f9df5f: mov ecx, eax
    *(bytes<0>*)<sym> = t629;

    // 0x141f9df61: mov dword ptr [rbp - 0x18], eax
    *(uint8_t*)0x7fff001fee18 = t630;
    *(uint32_t*)0x7fff001fee18 = t629;

    // 0x141f9df67: mov edx, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = t569;

    // 0x141f9df74: mov r10d, r14d
    *(bytes<0>*)<sym> = t631;

    // 0x141f9df77: and r10d, edx
    *(bytes<0>*)<sym> = t632;

    // 0x141f9df7a: or r10d, ecx
    *(bytes<0>*)<sym> = t633;

    // 0x141f9df82: add eax, edi
    *(bytes<0>*)<sym> = t634;

    // 0x141f9df86: sub eax, r15d
    *(bytes<0>*)<sym> = t635;

    // 0x141f9df89: sub eax, r10d
    *(bytes<0>*)<sym> = t636;

    // 0x141f9df8e: shl eax, 0x14
    *(bytes<0>*)<sym> = t637;

    // 0x141f9df9e: and r9d, r12d
    *(bytes<0>*)<sym> = t638;

    // 0x141f9dfa1: or r9d, eax
    *(bytes<0>*)<sym> = t639;

    // 0x141f9dfa4: mov dword ptr [rbp - 0x90], r9d
    *(uint8_t*)0x7fff001feda3 = t640;
    *(uint8_t*)0x7fff001feda2 = t641;
    *(uint8_t*)0x7fff001feda1 = t642;
    *(uint32_t*)0x7fff001feda0 = v5886;

    // 0x141f9dfb0: and ebx, eax
    *(bytes<0>*)<sym> = t643;

    // 0x141f9dfb2: and ecx, eax
    *(bytes<0>*)<sym> = t644;

    // 0x141f9dfb4: mov dword ptr [rbp - 0xc0], ecx
    *(uint8_t*)0x7fff001fed73 = t645;
    *(uint8_t*)0x7fff001fed72 = t646;
    *(uint8_t*)0x7fff001fed71 = t647;
    *(uint32_t*)0x7fff001fed70 = v5911;

    // 0x141f9dfd0: shr ecx, 0x1e
    *(bytes<0>*)<sym> = t648;

    // 0x141f9dfd7: shr eax, 0x1d
    *(bytes<0>*)<sym> = t649;

    // 0x141f9dfda: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t650;
    *(uint8_t*)0x7fff001fedde = t651;
    *(uint8_t*)0x7fff001feddd = t652;
    *(uint8_t*)0x7fff001feddc = t653;
    *(uint8_t*)0x7fff001feddb = t654;
    *(uint8_t*)0x7fff001fedda = t655;
    *(uint8_t*)0x7fff001fedd9 = t656;
    *(uint64_t*)0x7fff001fedd8 = v5957;

    // 0x141f9dfe2: cmp word ptr [rbp - 8], r9w
    *(bytes<0>*)<sym> = t657;

    // 0x141f9dfeb: mov edx, dword ptr [rbp - 0xc8]
    *(bytes<0>*)<sym> = t598;

    // 0x141f9dff7: mov eax, dword ptr [rbp - 0xd8]
    *(bytes<0>*)<sym> = t594;

    // 0x141f9dfff: add r11d, dword ptr [rbp - 4]
    *(bytes<0>*)<sym> = t658;

    // 0x141f9e003: test r11d, 0x3ff
    *(bytes<0>*)<sym> = t659;

    // 0x141f9e017: cmp ebx, eax
    *(bytes<0>*)<sym> = t660;

    // 0x141f9e020: mov eax, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t609;

    // 0x141f9e029: mov ebx, dword ptr [rbp - 0x14]
    *(bytes<0>*)<sym> = t613;

    // 0x141f9e02e: test edi, 0x3ff
    *(bytes<0>*)<sym> = t661;

    // 0x141f9e03c: cmp r8w, r9w
    *(bytes<0>*)<sym> = t662;

    // 0x141f9e048: mov r11d, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t616;

    // 0x141f9e04f: add esi, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t663;

    // 0x141f9e052: neg esi
    *(bytes<0>*)<sym> = t664;

    // 0x141f9e054: test esi, 0x3ff
    *(bytes<0>*)<sym> = t665;

    // 0x141f9e064: mov r11d, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t629;

    // 0x141f9e06b: or r10d, r15d
    *(bytes<0>*)<sym> = t666;

    // 0x141f9e071: shr r8d, 9
    *(bytes<0>*)<sym> = t667;

    // 0x141f9e075: neg r10d
    *(bytes<0>*)<sym> = t668;

    // 0x141f9e078: test r10d, 0x3ff
    *(bytes<0>*)<sym> = t669;

    // 0x141f9e086: cmp word ptr [rbp - 0xc0], r12w
    *(bytes<0>*)<sym> = t670;

    // 0x141f9e0be: movzx eax, cl
    *(bytes<0>*)<sym> = t671;
    *(bytes<0>*)<sym> = t672;

    // 0x141f9e0c1: shl eax, 0x1e
    *(bytes<0>*)<sym> = t673;

    // 0x141f9e0cf: and ecx, edx
    *(bytes<0>*)<sym> = t674;

    // 0x141f9e0d1: or ecx, eax
    *(bytes<0>*)<sym> = t675;

    // 0x141f9e0d3: mov dword ptr [rbp - 0x90], ecx
    *(uint8_t*)0x7fff001feda3 = t676;
    *(uint8_t*)0x7fff001feda2 = t677;
    *(uint8_t*)0x7fff001feda1 = t678;
    *(uint32_t*)0x7fff001feda0 = v6333;

    // 0x141f9e10a: mov qword ptr [rbp - 0x230], rdx
    *(uint8_t*)0x7fff001fec07 = 0xa0;
    *(uint8_t*)0x7fff001fec06 = 0x96;
    *(uint8_t*)0x7fff001fec05 = 0x26;
    *(uint8_t*)0x7fff001fec04 = 0x56;
    *(uint8_t*)0x7fff001fec03 = 0x2a;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x16;
    *(uint64_t*)0x7fff001fec00 = v6389;

    // 0x141f9e127: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v6412;

    // 0x141f9e17c: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v6236;

    // 0x141f9e196: cmp dx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f9e19f: cmp r8w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f9e1cb: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f9e1e7: cmp di, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f9e24e: cmp r13w, dx
    *(bytes<0>*)<sym> = 0xffff;

    // 0x141f9e269: test r11d, 0x3ff
    *(bytes<0>*)<sym> = 0x1;

    // 0x141f9e292: test r10d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f9e2a7: cmp r12d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f9e2b8: cmp word ptr [rbp - 0xc8], dx
    *(bytes<0>*)<sym> = 0xfffe;

    // 0x141f9e2ce: test r9d, 0x3ff
    *(bytes<0>*)<sym> = 0x3fe;

    // 0x141f9e2ee: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v7148;

    // 0x141f9e308: test ecx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f9e31b: cmp word ptr [rbp - 0x18], r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f9e36b: mov dword ptr [rbp - 0xc8], ecx
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x141f9e383: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7364;

    // 0x141f9e38a: cmp word ptr [rbp - 0xe0], si
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f9e3a6: test r8d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f9e3b7: cmp word ptr [rbp - 0x14], si
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f9e3ce: test edx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f9e3e1: cmp r13d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f9e3f5: test dword ptr [rbp - 0xc0], 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f9e408: cmp word ptr [rbp - 0x18], r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f9e433: test r11d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f9e46d: mov dword ptr [rbp - 0x58], ecx
    *(uint8_t*)0x7fff001feddb = 0x1c;
    *(uint8_t*)0x7fff001fedda = 0x34;
    *(uint8_t*)0x7fff001fedd9 = 0x6f;
    *(uint32_t*)0x7fff001fedd8 = 0x1c346fb1;

    // 0x141f9e4a1: mov qword ptr [rbp - 0x228], rdx
    *(uint8_t*)0x7fff001fec0f = 0xc;
    *(uint8_t*)0x7fff001fec0e = 0x96;
    *(uint8_t*)0x7fff001fec0d = 0xae;
    *(uint8_t*)0x7fff001fec0c = 0x1;
    *(uint8_t*)0x7fff001fec0b = 0x5c;
    *(uint8_t*)0x7fff001fec0a = 0xd0;
    *(uint8_t*)0x7fff001fec09 = 0x85;
    *(uint64_t*)0x7fff001fec08 = v7748;

    // 0x141f9e4cd: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v7784;

    // 0x141f9e518: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v7799;

    // 0x141f9e528: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v7776;

    // 0x141f9e542: cmp dx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f9e55a: cmp r8w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f9e561: mov dword ptr [rbp - 0x88], edx
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x141f9e570: cmp di, r8w
    *(bytes<0>*)<sym> = 0xfec7;

    // 0x141f9e58c: cmp bx, di
    *(bytes<0>*)<sym> = 0xfe7c;

    // 0x141f9e5e9: mov dword ptr [rbp - 0xe0], ebx
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x141f9e5f1: cmp r9w, si
    *(bytes<0>*)<sym> = 0xffff;

    // 0x141f9e5f8: mov dword ptr [rbp - 0xd8], ebx
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x141f9e608: test ecx, 0x3ff
    *(bytes<0>*)<sym> = 0x1;

    // 0x141f9e629: mov dword ptr [rbp - 0x80], ecx
    *(uint32_t*)0x7fff001fedb0 = 0x3a3;

    // 0x141f9e631: cmp dx, si
    *(bytes<0>*)<sym> = 0xfffe;

    // 0x141f9e639: mov dword ptr [rbp - 0xd0], ecx
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x141f9e64d: test r10d, 0x3ff
    *(bytes<0>*)<sym> = 0x3fe;

    // 0x141f9e66b: cmp r14w, dx
    *(bytes<0>*)<sym> = 0xff15;

    // 0x141f9e688: cmp r13w, r14w
    *(bytes<0>*)<sym> = 0xffd7;

    // 0x141f9e699: test eax, 0x3ff
    *(bytes<0>*)<sym> = 0x3d7;

    // 0x141f9e6ce: mov dword ptr [rbp - 0x78], eax
    *(uint32_t*)0x7fff001fedb8 = 0x31b;

    // 0x141f9e6fd: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v8670;

    // 0x141f9e704: cmp word ptr [rbp - 0x50], dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f9e71d: test r12d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f9e732: cmp r13w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f9e752: test r11d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f9e76d: test ecx, 0x3ff
    *(bytes<0>*)<sym> = 0x2bf;

    // 0x141f9e779: cmp word ptr [rbp - 0x78], r14w
    *(bytes<0>*)<sym> = 0x2bf;

    // 0x141f9e78b: cmp r14w, r13w
    *(bytes<0>*)<sym> = 0xfcb9;

    // 0x141f9e7ac: mov dword ptr [rbp - 0x38], ecx
    *(uint8_t*)0x7fff001fedfb = 0xf1;
    *(uint8_t*)0x7fff001fedfa = 0xb6;
    *(uint8_t*)0x7fff001fedf9 = 0x28;
    *(uint32_t*)0x7fff001fedf8 = 0xf1b62825;

    // 0x141f9e7e9: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xdbee4e604364387;

    // 0x141f9e7fd: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xdbee4e604364388;

    // 0x141f9e832: mov qword ptr [rbp - 0x210], rsi
    *(uint8_t*)0x7fff001fec27 = 0x44;
    *(uint8_t*)0x7fff001fec26 = 0xd5;
    *(uint8_t*)0x7fff001fec25 = 0xb8;
    *(uint8_t*)0x7fff001fec24 = 0x19;
    *(uint8_t*)0x7fff001fec23 = 0x38;
    *(uint8_t*)0x7fff001fec22 = 0xad;
    *(uint8_t*)0x7fff001fec21 = 0x84;
    *(uint64_t*)0x7fff001fec20 = v9092;

    // 0x141f9e8d3: cmp r10, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f9e8db: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f9e8f2: mov qword ptr [rbp - 0x218], rax
    *(uint8_t*)0x7fff001fec1f = 0x7d;
    *(uint8_t*)0x7fff001fec1e = 0x8;
    *(uint8_t*)0x7fff001fec1d = 0xdd;
    *(uint8_t*)0x7fff001fec1c = 0x5;
    *(uint8_t*)0x7fff001fec1b = 0x46;
    *(uint8_t*)0x7fff001fec1a = 0x89;
    *(uint8_t*)0x7fff001fec19 = 0x63;
    *(uint64_t*)0x7fff001fec18 = v9335;

    // 0x141f9e91d: mov qword ptr [rbp - 0x200], rax
    *(uint8_t*)0x7fff001fec37 = 0x7d;
    *(uint8_t*)0x7fff001fec36 = 0x8;
    *(uint8_t*)0x7fff001fec35 = 0xdd;
    *(uint8_t*)0x7fff001fec34 = 0x5;
    *(uint8_t*)0x7fff001fec33 = 0x46;
    *(uint8_t*)0x7fff001fec32 = 0x89;
    *(uint8_t*)0x7fff001fec31 = 0x63;
    *(uint64_t*)0x7fff001fec30 = v9385;

    // 0x141f9e9fe: mov qword ptr [rbp - 0x220], r10
    *(uint8_t*)0x7fff001fec17 = 0xff;
    *(uint8_t*)0x7fff001fec16 = 0xc3;
    *(uint8_t*)0x7fff001fec15 = 0xc9;
    *(uint8_t*)0x7fff001fec14 = 0xbd;
    *(uint8_t*)0x7fff001fec13 = 0xf4;
    *(uint8_t*)0x7fff001fec12 = 0x81;
    *(uint8_t*)0x7fff001fec11 = 0x3a;
    *(uint64_t*)0x7fff001fec10 = v9644;

    // 0x141f9ea56: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x25cc231d03063172;

    // 0x141f9ea91: mov qword ptr [rbp - 0x1f0], r10
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v9809;

    // 0x141f9eb63: mov qword ptr [rbp - 0x1e8], r9
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v10056;

    // 0x141f9ebad: and ebx, r11d
    *(bytes<0>*)<sym> = t679;

    // 0x141f9ebb0: mov qword ptr [rbp - 0x1e0], rbx
    *(uint8_t*)0x7fff001fec57 = t680;
    *(uint8_t*)0x7fff001fec56 = t681;
    *(uint8_t*)0x7fff001fec55 = t682;
    *(uint8_t*)0x7fff001fec54 = t683;
    *(uint8_t*)0x7fff001fec53 = t684;
    *(uint8_t*)0x7fff001fec52 = t685;
    *(uint8_t*)0x7fff001fec51 = t686;
    *(uint64_t*)0x7fff001fec50 = v10147;

    // 0x141f9ebe4: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x29786eee826be2fa;

    // 0x141f9ecf4: mov qword ptr [rbp - 0x1d8], r9
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v10524;

    // 0x141f9ed07: and r12d, ebx
    *(bytes<0>*)<sym> = t687;

    // 0x141f9ed0a: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = t688;
    *(uint8_t*)0x7fff001fed56 = t689;
    *(uint8_t*)0x7fff001fed55 = t690;
    *(uint8_t*)0x7fff001fed54 = t691;
    *(uint8_t*)0x7fff001fed53 = t692;
    *(uint8_t*)0x7fff001fed52 = t693;
    *(uint8_t*)0x7fff001fed51 = t694;
    *(uint64_t*)0x7fff001fed50 = v10558;

    // 0x141f9ed40: mov qword ptr [rbp - 0x208], r10
    *(uint8_t*)0x7fff001fec2f = t695;
    *(uint8_t*)0x7fff001fec2e = t696;
    *(uint8_t*)0x7fff001fec2d = t697;
    *(uint8_t*)0x7fff001fec2c = t698;
    *(uint8_t*)0x7fff001fec2b = t699;
    *(uint8_t*)0x7fff001fec2a = t700;
    *(uint8_t*)0x7fff001fec29 = t701;
    *(uint64_t*)0x7fff001fec28 = v10627;

    // 0x141f9ee68: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v10967;

    // 0x141f9eead: mov qword ptr [rbp - 0x1f8], r15
    *(uint8_t*)0x7fff001fec3f = 0x84;
    *(uint8_t*)0x7fff001fec3e = 0x1a;
    *(uint8_t*)0x7fff001fec3d = 0x6c;
    *(uint8_t*)0x7fff001fec3c = 0x9a;
    *(uint8_t*)0x7fff001fec3b = 0x8b;
    *(uint8_t*)0x7fff001fec3a = 0x46;
    *(uint8_t*)0x7fff001fec39 = 0x56;
    *(uint64_t*)0x7fff001fec38 = v11060;

    // 0x141f9eee7: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v11042;

    // 0x141f9eef5: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t702;
    *(uint8_t*)0x7fff001fed5e = t703;
    *(uint8_t*)0x7fff001fed5d = t704;
    *(uint8_t*)0x7fff001fed5c = t705;
    *(uint8_t*)0x7fff001fed5b = t706;
    *(uint8_t*)0x7fff001fed5a = t707;
    *(uint8_t*)0x7fff001fed59 = t708;
    *(uint64_t*)0x7fff001fed58 = v11163;

    // 0x141f9ef1e: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fec67 = t709;
    *(uint8_t*)0x7fff001fec66 = t710;
    *(uint8_t*)0x7fff001fec65 = t711;
    *(uint8_t*)0x7fff001fec64 = t712;
    *(uint8_t*)0x7fff001fec63 = t713;
    *(uint8_t*)0x7fff001fec62 = t714;
    *(uint8_t*)0x7fff001fec61 = t715;
    *(uint64_t*)0x7fff001fec60 = v11223;

    // 0x141f9ef34: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v11248;

    // 0x141f9ef75: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v11309;

    // 0x141f9ef91: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v11354;

    // 0x141f9efc3: lea edx, [rax + rcx]
    *(bytes<0>*)<sym> = t716;

    // 0x141f9efc9: sub edx, r14d
    *(bytes<0>*)<sym> = t717;

    // 0x141f9efcf: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v11471;

    // 0x141f9efec: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v11530;

    // 0x141f9f002: sub edx, r8d
    *(bytes<0>*)<sym> = t718;

    // 0x141f9f013: lea r14d, [rdx + rcx]
    *(bytes<0>*)<sym> = t719;

    // 0x141f9f021: and edx, ecx
    *(bytes<0>*)<sym> = t720;

    // 0x141f9f023: add edx, edx
    *(bytes<0>*)<sym> = t721;

    // 0x141f9f028: sub eax, edx
    *(bytes<0>*)<sym> = t722;

    // 0x141f9f02c: and eax, 0xde2127
    *(bytes<0>*)<sym> = t723;

    // 0x141f9f031: add eax, eax
    *(bytes<0>*)<sym> = t724;

    // 0x141f9f033: neg edx
    *(bytes<0>*)<sym> = t725;

    // 0x141f9f035: add edx, r14d
    *(bytes<0>*)<sym> = t726;

    // 0x141f9f038: add edx, 0x2de2127
    *(bytes<0>*)<sym> = t727;

    // 0x141f9f040: sub edx, eax
    *(bytes<0>*)<sym> = t728;

    // 0x141f9f082: mov qword ptr [rbp - 0xa0], r12
    *(uint64_t*)0x7fff001fed90 = v11786;

    // 0x141f9f089: and dword ptr [rbp - 0xf0], r11d
    *(uint32_t*)0x7fff001fed40 = 0x400;

    // 0x141f9f097: mov qword ptr [rbp - 0x60], r12
    *(uint64_t*)0x7fff001fedd0 = v11818;

    // 0x141f9f0a9: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v11850;

    // 0x141f9f0bb: mov qword ptr [rbp - 0x30], r12
    *(uint64_t*)0x7fff001fee00 = v11882;

    // 0x141f9f0c9: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v11912;

    // 0x141f9f0d0: and r8d, r11d
    *(bytes<0>*)<sym> = t729;

    // 0x141f9f0d3: mov dword ptr [rbp - 0x14], r8d
    *(uint8_t*)0x7fff001fee1f = t730;
    *(uint8_t*)0x7fff001fee1e = t731;
    *(uint8_t*)0x7fff001fee1d = t732;
    *(uint8_t*)0x7fff001fee1c = t733;
    *(uint32_t*)0x7fff001fee1c = v11932;

    // 0x141f9f0d7: and r15d, r11d
    *(bytes<0>*)<sym> = t734;

    // 0x141f9f0da: mov dword ptr [rbp - 0xb4], r15d
    *(uint8_t*)0x7fff001fed7f = t735;
    *(uint8_t*)0x7fff001fed7e = t736;
    *(uint8_t*)0x7fff001fed7d = t737;
    *(uint8_t*)0x7fff001fed7c = t738;
    *(uint32_t*)0x7fff001fed7c = v11947;

    // 0x141f9f0e1: and ebx, r11d
    *(bytes<0>*)<sym> = t734;

    // 0x141f9f0e4: mov qword ptr [rbp - 0x130], rbx
    *(uint8_t*)0x7fff001fed07 = t739;
    *(uint8_t*)0x7fff001fed06 = t740;
    *(uint8_t*)0x7fff001fed05 = t741;
    *(uint8_t*)0x7fff001fed04 = t742;
    *(uint8_t*)0x7fff001fed03 = t743;
    *(uint8_t*)0x7fff001fed02 = t744;
    *(uint8_t*)0x7fff001fed01 = t745;
    *(uint64_t*)0x7fff001fed00 = v11963;

    // 0x141f9f0eb: and ecx, r11d
    *(bytes<0>*)<sym> = t746;

    // 0x141f9f0ee: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t747;
    *(uint8_t*)0x7fff001fed76 = t748;
    *(uint8_t*)0x7fff001fed75 = t749;
    *(uint8_t*)0x7fff001fed74 = t750;
    *(uint8_t*)0x7fff001fed73 = t751;
    *(uint8_t*)0x7fff001fed72 = t752;
    *(uint8_t*)0x7fff001fed71 = t753;
    *(uint64_t*)0x7fff001fed70 = v11982;

    // 0x141f9f0f5: and esi, r11d
    *(bytes<0>*)<sym> = t754;

    // 0x141f9f0f8: mov dword ptr [rbp - 0x174], esi
    *(uint8_t*)0x7fff001fecbf = t755;
    *(uint8_t*)0x7fff001fecbe = t756;
    *(uint8_t*)0x7fff001fecbd = t757;
    *(uint8_t*)0x7fff001fecbc = t758;
    *(uint32_t*)0x7fff001fecbc = v12000;

    // 0x141f9f0fe: and edx, r11d
    *(bytes<0>*)<sym> = t759;

    // 0x141f9f101: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t760;
    *(uint8_t*)0x7fff001fedae = t761;
    *(uint8_t*)0x7fff001fedad = t762;
    *(uint8_t*)0x7fff001fedac = t763;
    *(uint8_t*)0x7fff001fedab = t764;
    *(uint8_t*)0x7fff001fedaa = t765;
    *(uint8_t*)0x7fff001feda9 = t766;
    *(uint64_t*)0x7fff001feda8 = v12016;

    // 0x141f9f116: mov dword ptr [rbp - 0x178], r12d
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint8_t*)0x7fff001fecb8 = 0x0;
    *(uint32_t*)0x7fff001fecb8 = 0x0;

    // 0x141f9f123: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v12061;

    // 0x141f9f141: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v12099;

    // 0x141f9f14a: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v12119;

    // 0x141f9f157: cmp edi, r11d
    *(bytes<0>*)<sym> = 0xfffffc00;

    // 0x141f9f160: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v12154;

    // 0x141f9f191: shr r10d, 0x1a
    *(bytes<0>*)<sym> = t767;

    // 0x141f9f195: mov qword ptr [rbp - 0x1c0], r10
    *(uint8_t*)0x7fff001fec77 = t768;
    *(uint8_t*)0x7fff001fec76 = t769;
    *(uint8_t*)0x7fff001fec75 = t770;
    *(uint8_t*)0x7fff001fec74 = t771;
    *(uint8_t*)0x7fff001fec73 = t772;
    *(uint8_t*)0x7fff001fec72 = t773;
    *(uint8_t*)0x7fff001fec71 = t774;
    *(uint64_t*)0x7fff001fec70 = v12235;

    // 0x141f9f1a5: cmp dword ptr [rbp - 4], r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f9f1b9: cmp r15d, r11d
    *(bytes<0>*)<sym> = 0xfffff800;

    // 0x141f9f1c5: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v12300;

    // 0x141f9f1d9: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v12329;

    // 0x141f9f1ed: cmp edx, r13d
    *(bytes<0>*)<sym> = 0xfffffc00;

    // 0x141f9f1f4: mov dword ptr [rbp - 0xe8], esi
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x141f9f1fe: add ecx, r11d
    *(bytes<0>*)<sym> = t775;

    // 0x141f9f205: cmp edx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f9f217: mov qword ptr [rbp - 0x1b0], r8
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v12206;

    // 0x141f9f221: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v12196;

    // 0x141f9f229: mov dword ptr [rbp - 0x160], r10d
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint8_t*)0x7fff001fecd0 = 0x0;
    *(uint32_t*)0x7fff001fecd0 = 0x0;

    // 0x141f9f233: mov dword ptr [rbp - 0x16c], r10d
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint32_t*)0x7fff001fecc4 = 0x0;

    // 0x141f9f23a: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v12171;

    // 0x141f9f244: mov dword ptr [rbp - 0x18], r14d
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint8_t*)0x7fff001fee18 = 0x0;
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x141f9f24b: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v12497;

    // 0x141f9f25b: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v12518;

    // 0x141f9f269: cmp esi, dword ptr [rbp - 0x108]
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f9f272: mov dword ptr [rbp - 8], eax
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x141f9f277: cmp dword ptr [rbp - 0x10], r13d
    *(bytes<0>*)<sym> = 0xfffff800;

    // 0x141f9f27e: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v12589;

    // 0x141f9f2b3: mov dword ptr [rbp - 0x170], esi
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint8_t*)0x7fff001fecc0 = 0x0;
    *(uint32_t*)0x7fff001fecc0 = 0x0;

    // 0x141f9f2bc: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v12546;

    // 0x141f9f2c6: mov dword ptr [rbp - 0x15c], r15d
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint32_t*)0x7fff001fecd4 = 0x0;

    // 0x141f9f2da: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v12697;

    // 0x141f9f2eb: mov dword ptr [rbp - 0x168], esi
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint8_t*)0x7fff001fecc8 = 0x0;
    *(uint32_t*)0x7fff001fecc8 = 0x0;

    // 0x141f9f2f6: mov dword ptr [rbp - 0x164], esi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint32_t*)0x7fff001feccc = 0x0;

    // 0x141f9f305: cmp dword ptr [rbp - 0x11c], r14d
    *(bytes<0>*)<sym> = 0xfffffc00;

    // 0x141f9f310: mov dword ptr [rbp - 0x144], esi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint32_t*)0x7fff001fecec = 0x0;

    // 0x141f9f31c: cmp edi, dword ptr [rbp - 0x108]
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f9f326: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v12794;

    // 0x141f9f383: mov dword ptr [rbp - 0x108], eax
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint32_t*)0x7fff001fed28 = 0x0;

    // 0x141f9f38c: mov qword ptr [rbp - 0x1a8], r15
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v12914;

    // 0x141f9f399: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v12935;

    // 0x141f9f3a4: mov dword ptr [rbp - 0x158], esi
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint8_t*)0x7fff001fecd8 = 0x0;
    *(uint32_t*)0x7fff001fecd8 = 0x0;

    // 0x141f9f3af: mov dword ptr [rbp - 0x11c], eax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint32_t*)0x7fff001fed14 = 0x0;

    // 0x141f9f3bb: cmp edi, dword ptr [rbp - 0xb4]
    *(bytes<0>*)<sym> = t776;

    // 0x141f9f3c4: mov dword ptr [rbp - 0x10], eax
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint32_t*)0x7fff001fee20 = t777;

    // 0x141f9f3c9: cmp edi, r14d
    *(bytes<0>*)<sym> = 0xfffff800;

    // 0x141f9f3cf: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v13026;

    // 0x141f9f438: mov dword ptr [rbp - 0x110], eax
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint32_t*)0x7fff001fed20 = 0x0;

    // 0x141f9f448: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v13182;

    // 0x141f9f453: mov dword ptr [rbp - 0x154], edi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint32_t*)0x7fff001fecdc = 0x0;

    // 0x141f9f45e: mov dword ptr [rbp - 0xb8], eax
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint8_t*)0x7fff001fed78 = 0x0;
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x141f9f46d: cmp esi, dword ptr [rbp - 0x14]
    *(bytes<0>*)<sym> = t778;

    // 0x141f9f473: mov dword ptr [rbp - 0x118], eax
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint32_t*)0x7fff001fed18 = t779;

    // 0x141f9f47b: cmp esi, dword ptr [rbp - 0xb4]
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f9f484: mov dword ptr [rbp - 0xa8], eax
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x141f9f491: shr eax, 0x19
    *(bytes<0>*)<sym> = t780;

    // 0x141f9f49b: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint64_t*)0x7fff001fee08 = v13294;

    // 0x141f9f4df: mov dword ptr [rbp - 0xf8], ebx
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint32_t*)0x7fff001fed38 = 0x0;

    // 0x141f9f4fa: mov dword ptr [rbp - 0x150], r8d
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint8_t*)0x7fff001fece0 = 0x0;
    *(uint32_t*)0x7fff001fece0 = 0x0;

    // 0x141f9f506: mov dword ptr [rbp - 0xb4], eax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint32_t*)0x7fff001fed7c = 0x0;

    // 0x141f9f52c: mov r9d, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t777;

    // 0x141f9f530: add ecx, r9d
    *(bytes<0>*)<sym> = t781;

    // 0x141f9f53c: add ecx, dword ptr [rbp - 0x118]
    *(bytes<0>*)<sym> = t782;

    // 0x141f9f554: and eax, r12d
    *(bytes<0>*)<sym> = t783;

    // 0x141f9f557: mov dword ptr [rbp - 0x28], eax
    *(uint8_t*)0x7fff001fee0b = t784;
    *(uint8_t*)0x7fff001fee0a = t785;
    *(uint8_t*)0x7fff001fee09 = t786;
    *(uint32_t*)0x7fff001fee08 = v13591;

    // 0x141f9f563: cmp r12d, dword ptr [rbp - 0x14]
    *(bytes<0>*)<sym> = t787;

    // 0x141f9f56a: mov r12d, eax
    *(bytes<0>*)<sym> = t788;

    // 0x141f9f56d: mov dword ptr [rbp - 0x14], eax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = t789;
    *(uint32_t*)0x7fff001fee1c = t788;

    // 0x141f9f599: add r11d, r9d
    *(bytes<0>*)<sym> = t790;

    // 0x141f9f5b3: shr esi, 0x19
    *(bytes<0>*)<sym> = t791;

    // 0x141f9f5b8: mov dword ptr [rbp - 0x98], ebx
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x141f9f5c4: lea esi, [rsi + r11*2]
    *(bytes<0>*)<sym> = t792;

    // 0x141f9f5c8: and esi, eax
    *(bytes<0>*)<sym> = t793;

    // 0x141f9f5cf: and edi, eax
    *(bytes<0>*)<sym> = t794;

    // 0x141f9f5d1: mov dword ptr [rbp - 0x148], edi
    *(uint8_t*)0x7fff001feceb = t795;
    *(uint8_t*)0x7fff001fecea = t796;
    *(uint8_t*)0x7fff001fece9 = t797;
    *(uint8_t*)0x7fff001fece8 = t798;
    *(uint32_t*)0x7fff001fece8 = v13791;

    // 0x141f9f5da: and edx, eax
    *(bytes<0>*)<sym> = t794;

    // 0x141f9f5dc: mov dword ptr [rbp - 0x14c], edx
    *(uint8_t*)0x7fff001fece7 = t799;
    *(uint8_t*)0x7fff001fece6 = t800;
    *(uint8_t*)0x7fff001fece5 = t801;
    *(uint8_t*)0x7fff001fece4 = t802;
    *(uint32_t*)0x7fff001fece4 = v13808;

    // 0x141f9f5e2: add esi, r12d
    *(bytes<0>*)<sym> = t803;

    // 0x141f9f5e5: mov dword ptr [rbp - 0x30], esi
    *(uint8_t*)0x7fff001fee03 = t804;
    *(uint8_t*)0x7fff001fee02 = t805;
    *(uint8_t*)0x7fff001fee01 = t806;
    *(uint32_t*)0x7fff001fee00 = v13823;

    // 0x141f9f5e8: sub ecx, esi
    *(bytes<0>*)<sym> = t807;

    // 0x141f9f5ec: and edx, eax
    *(bytes<0>*)<sym> = t808;

    // 0x141f9f5ee: mov dword ptr [rbp - 0x40], edx
    *(uint8_t*)0x7fff001fedf3 = t809;
    *(uint8_t*)0x7fff001fedf2 = t810;
    *(uint8_t*)0x7fff001fedf1 = t811;
    *(uint32_t*)0x7fff001fedf0 = v13850;

    // 0x141f9f5fe: cmp edx, r10d
    *(bytes<0>*)<sym> = t812;

    // 0x141f9f603: adc eax, 0x1d
    *(bytes<0>*)<sym> = t813;

    // 0x141f9f60f: cmp r8d, edx
    *(bytes<0>*)<sym> = t814;

    // 0x141f9f616: mov ebx, esi
    *(bytes<0>*)<sym> = t815;

    // 0x141f9f618: mov dword ptr [rbp - 0x130], esi
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint32_t*)0x7fff001fed00 = t815;

    // 0x141f9f636: mov qword ptr [rdx + rsi], rdi
    *(uint8_t*)0x7fff001febb7 = 0xd5;
    *(uint8_t*)0x7fff001febb6 = 0xa5;
    *(uint8_t*)0x7fff001febb5 = 0x1c;
    *(uint8_t*)0x7fff001febb4 = 0xa2;
    *(uint64_t*)0x7fff001febb0 = v13921;

    // 0x141f9f63d: shr edx, 0x19
    *(bytes<0>*)<sym> = t816;

    // 0x141f9f640: lea esi, [rdx + rcx*2]
    *(bytes<0>*)<sym> = t817;

    // 0x141f9f643: and esi, 0x3b
    *(bytes<0>*)<sym> = t818;

    // 0x141f9f646: mov dword ptr [rbp - 0x100], esi
    *(uint8_t*)0x7fff001fed33 = t819;
    *(uint8_t*)0x7fff001fed32 = t820;
    *(uint8_t*)0x7fff001fed31 = t821;
    *(uint32_t*)0x7fff001fed30 = v13947;

    // 0x141f9f653: and ecx, edx
    *(bytes<0>*)<sym> = t822;

    // 0x141f9f655: mov dword ptr [rbp - 0x50], ecx
    *(uint8_t*)0x7fff001fede3 = t823;
    *(uint8_t*)0x7fff001fede2 = t824;
    *(uint8_t*)0x7fff001fede1 = t825;
    *(uint32_t*)0x7fff001fede0 = v13966;

    // 0x141f9f658: sub eax, ebx
    *(bytes<0>*)<sym> = t826;

    // 0x141f9f65a: sub eax, esi
    *(bytes<0>*)<sym> = t827;

    // 0x141f9f65c: and edx, eax
    *(bytes<0>*)<sym> = t828;

    // 0x141f9f65e: mov dword ptr [rbp - 0xc0], edx
    *(uint8_t*)0x7fff001fed73 = t829;
    *(uint8_t*)0x7fff001fed72 = t830;
    *(uint8_t*)0x7fff001fed71 = t831;
    *(uint32_t*)0x7fff001fed70 = v13999;

    // 0x141f9f66b: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t832;
    *(uint8_t*)0x7fff001fedae = t833;
    *(uint8_t*)0x7fff001fedad = t834;
    *(uint8_t*)0x7fff001fedac = t835;
    *(uint8_t*)0x7fff001fedab = t836;
    *(uint8_t*)0x7fff001fedaa = t837;
    *(uint8_t*)0x7fff001feda9 = t838;
    *(uint64_t*)0x7fff001feda8 = v14021;

    // 0x141f9f67a: cmp dword ptr [rbp - 0x68], ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f9f69c: cmp dword ptr [rbp - 0x1b0], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f9f6ae: mov dword ptr [rbp - 0x68], ecx
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x141f9f6b9: cmp dword ptr [rbp - 0x190], ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f9f6db: cmp dword ptr [rbp - 0x1b8], ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f9f713: mov dword ptr [rbp - 0x70], edx
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x141f9f71e: add dword ptr [rbp - 0x1c], ecx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint32_t*)0x7fff001fee14 = 0x0;

    // 0x141f9f734: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f9f73c: mov dword ptr [rbp - 0xb0], esi
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x141f9f744: cmp ecx, dword ptr [rbp - 0x168]
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f9f74f: cmp dword ptr [rbp - 0x170], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f9f76a: cmp dword ptr [rbp - 0x78], r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f9f780: test r9d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f9f78f: mov dword ptr [rbp - 4], esi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint32_t*)0x7fff001fee2c = 0x0;

    // 0x141f9f794: cmp dword ptr [rbp - 0x11c], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f9f7a0: cmp dword ptr [rbp - 0x108], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f9f7be: cmp dword ptr [rbp - 0x178], r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f9f7df: mov dword ptr [rcx + rdx], esi
    *(uint8_t*)0x7fff001febb3 = t676;
    *(uint8_t*)0x7fff001febb2 = t677;
    *(uint8_t*)0x7fff001febb1 = t678;
    *(uint32_t*)0x7fff001febb0 = v6333;

    // 0x141f9f7e8: test r14d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f9f7fb: cmp dword ptr [rbp - 0xb8], r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f9f81f: cmp dword ptr [rbp - 0x110], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f9f83a: mov edx, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t777;

    // 0x141f9f83d: add ecx, edx
    *(bytes<0>*)<sym> = t839;

    // 0x141f9f842: and eax, edx
    *(bytes<0>*)<sym> = t840;

    // 0x141f9f854: cmp ecx, r14d
    *(bytes<0>*)<sym> = t841;

    // 0x141f9f85b: or r13d, eax
    *(bytes<0>*)<sym> = t842;

    // 0x141f9f860: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f9f87a: mov dword ptr [rcx + rdx], esi
    *(uint8_t*)0x7fff001febb3 = 0xf1;
    *(uint8_t*)0x7fff001febb2 = 0xb6;
    *(uint8_t*)0x7fff001febb1 = 0x28;
    *(uint32_t*)0x7fff001febb0 = 0xf1b62825;

    // 0x141f9f880: cmp dword ptr [rbp - 0xf8], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f9f89b: mov edx, dword ptr [rbp - 0x118]
    *(bytes<0>*)<sym> = t779;

    // 0x141f9f8a1: add ecx, edx
    *(bytes<0>*)<sym> = t843;

    // 0x141f9f8a6: and eax, edx
    *(bytes<0>*)<sym> = t844;

    // 0x141f9f8b5: cmp ecx, r9d
    *(bytes<0>*)<sym> = t845;

    // 0x141f9f8bc: or r11d, eax
    *(bytes<0>*)<sym> = t846;

    // 0x141f9f8c1: cmp ecx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f9f8df: mov qword ptr [rcx + rdx], rsi
    *(uint8_t*)0x7fff001ff00f = 0x7d;
    *(uint8_t*)0x7fff001ff00e = 0x8;
    *(uint8_t*)0x7fff001ff00d = 0xdd;
    *(uint8_t*)0x7fff001ff00c = 0x5;
    *(uint8_t*)0x7fff001ff00b = 0x46;
    *(uint8_t*)0x7fff001ff00a = 0x89;
    *(uint8_t*)0x7fff001ff009 = 0x63;
    *(uint64_t*)0x7fff001ff008 = v14791;

    // 0x141f9f8e5: cmp dword ptr [rbp - 0x98], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f9f8fa: cmp dword ptr [rbp - 0x40], r9d
    *(bytes<0>*)<sym> = t847;

    // 0x141f9f903: cmp dword ptr [rbp - 0x30], 0
    *(bytes<0>*)<sym> = v13823;

    // 0x141f9f90a: and eax, dword ptr [rbp - 0x14]
    *(bytes<0>*)<sym> = t848;

    // 0x141f9f90d: or eax, edx
    *(bytes<0>*)<sym> = t849;

    // 0x141f9f911: mov ecx, dword ptr [rbp - 0x130]
    *(bytes<0>*)<sym> = t815;

    // 0x141f9f917: add dword ptr [rbp - 0x100], ecx
    *(uint8_t*)0x7fff001fed33 = t850;
    *(uint8_t*)0x7fff001fed32 = t851;
    *(uint8_t*)0x7fff001fed31 = t852;
    *(uint32_t*)0x7fff001fed30 = t853;

    // 0x141f9f920: and edx, ecx
    *(bytes<0>*)<sym> = t854;

    // 0x141f9f928: cmp dword ptr [rbp - 0xc0], r9d
    *(bytes<0>*)<sym> = t855;

    // 0x141f9f932: or ecx, edx
    *(bytes<0>*)<sym> = t856;

    // 0x141f9f944: add ebx, ecx
    *(bytes<0>*)<sym> = t857;

    // 0x141f9f958: cmp r9d, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t858;

    // 0x141f9f96e: mov qword ptr [r9], rcx
    *(uint8_t*)0x7fff001fee47 = t859;
    *(uint8_t*)0x7fff001fee46 = t860;
    *(uint8_t*)0x7fff001fee45 = t861;
    *(uint8_t*)0x7fff001fee44 = t862;
    *(uint8_t*)0x7fff001fee43 = t863;
    *(uint8_t*)0x7fff001fee42 = t864;
    *(uint8_t*)0x7fff001fee41 = t865;
    *(uint64_t*)0x7fff001fee40 = v15060;

    // 0x141f9f978: mov qword ptr [r9 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t866;
    *(uint8_t*)0x7fff001fee4e = t867;
    *(uint8_t*)0x7fff001fee4d = t868;
    *(uint8_t*)0x7fff001fee4c = t869;
    *(uint8_t*)0x7fff001fee4b = t870;
    *(uint8_t*)0x7fff001fee4a = t871;
    *(uint8_t*)0x7fff001fee49 = t872;
    *(uint64_t*)0x7fff001fee48 = v15073;

    // 0x141f9f97c: sub edi, ebx
    *(bytes<0>*)<sym> = t873;

    // 0x141f9fa2b: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t874;
    *(uint8_t*)0x7fff001fedf6 = t875;
    *(uint8_t*)0x7fff001fedf5 = t876;
    *(uint8_t*)0x7fff001fedf4 = t877;
    *(uint8_t*)0x7fff001fedf3 = t878;
    *(uint8_t*)0x7fff001fedf2 = t879;
    *(uint8_t*)0x7fff001fedf1 = t880;
    *(uint64_t*)0x7fff001fedf0 = v15234;

    // 0x141f9fa55: mov qword ptr [r9 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t881;
    *(uint8_t*)0x7fff001fef36 = t882;
    *(uint8_t*)0x7fff001fef35 = t883;
    *(uint8_t*)0x7fff001fef34 = t884;
    *(uint8_t*)0x7fff001fef33 = t885;
    *(uint8_t*)0x7fff001fef32 = t886;
    *(uint8_t*)0x7fff001fef31 = t887;
    *(uint64_t*)0x7fff001fef30 = v15306;

    // 0x141f9fa70: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0xaa;
    *(uint8_t*)0x7fff001fed9e = 0x1b;
    *(uint8_t*)0x7fff001fed9d = 0xb1;
    *(uint8_t*)0x7fff001fed9c = 0x1d;
    *(uint8_t*)0x7fff001fed9b = 0xed;
    *(uint8_t*)0x7fff001fed9a = 0xab;
    *(uint8_t*)0x7fff001fed99 = 0x7c;
    *(uint64_t*)0x7fff001fed98 = v15329;

    // 0x141f9fa84: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x84;
    *(uint8_t*)0x7fff001fedee = 0x2;
    *(uint8_t*)0x7fff001feded = 0x5b;
    *(uint8_t*)0x7fff001fedec = 0x9e;
    *(uint8_t*)0x7fff001fedeb = 0x82;
    *(uint8_t*)0x7fff001fedea = 0x3;
    *(uint8_t*)0x7fff001fede9 = 0x11;
    *(uint64_t*)0x7fff001fede8 = v15349;

    // 0x141f9fb4f: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t888;
    *(uint8_t*)0x7fff001fed86 = t889;
    *(uint8_t*)0x7fff001fed85 = t890;
    *(uint8_t*)0x7fff001fed84 = t891;
    *(uint8_t*)0x7fff001fed83 = t892;
    *(uint8_t*)0x7fff001fed82 = t893;
    *(uint8_t*)0x7fff001fed81 = t894;
    *(uint64_t*)0x7fff001fed80 = v15526;

    // 0x141f9fbaa: mov qword ptr [rdx + 0x100], rbx
    *(uint8_t*)0x7fff001fef47 = t895;
    *(uint8_t*)0x7fff001fef46 = t896;
    *(uint8_t*)0x7fff001fef45 = t897;
    *(uint8_t*)0x7fff001fef44 = t898;
    *(uint8_t*)0x7fff001fef43 = t899;
    *(uint8_t*)0x7fff001fef42 = t900;
    *(uint8_t*)0x7fff001fef41 = t901;
    *(uint64_t*)0x7fff001fef40 = v15636;

    // 0x141f9fc4d: mov qword ptr [rdx + 0x158], r14
    *(uint8_t*)0x7fff001fef9f = t902;
    *(uint8_t*)0x7fff001fef9e = t903;
    *(uint8_t*)0x7fff001fef9d = t904;
    *(uint8_t*)0x7fff001fef9c = t905;
    *(uint8_t*)0x7fff001fef9b = t906;
    *(uint8_t*)0x7fff001fef9a = t907;
    *(uint8_t*)0x7fff001fef99 = t908;
    *(uint64_t*)0x7fff001fef98 = v15791;

    // 0x141f9fcc6: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t909;
    *(uint8_t*)0x7fff001fefb6 = t910;
    *(uint8_t*)0x7fff001fefb5 = t911;
    *(uint8_t*)0x7fff001fefb4 = t912;
    *(uint8_t*)0x7fff001fefb3 = t913;
    *(uint8_t*)0x7fff001fefb2 = t914;
    *(uint8_t*)0x7fff001fefb1 = t915;
    *(uint64_t*)0x7fff001fefb0 = v15916;

    // 0x141f9fd10: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t916;
    *(uint8_t*)0x7fff001fefde = t917;
    *(uint8_t*)0x7fff001fefdd = t918;
    *(uint8_t*)0x7fff001fefdc = t919;
    *(uint8_t*)0x7fff001fefdb = t920;
    *(uint8_t*)0x7fff001fefda = t921;
    *(uint8_t*)0x7fff001fefd9 = t922;
    *(uint64_t*)0x7fff001fefd8 = v15999;

    // 0x141f9fd4b: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t923;
    *(uint8_t*)0x7fff001fefe6 = t924;
    *(uint8_t*)0x7fff001fefe5 = t925;
    *(uint8_t*)0x7fff001fefe4 = t926;
    *(uint8_t*)0x7fff001fefe3 = t927;
    *(uint8_t*)0x7fff001fefe2 = t928;
    *(uint8_t*)0x7fff001fefe1 = t929;
    *(uint64_t*)0x7fff001fefe0 = v16052;

    // 0x14044cd33: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0xcd;
    *(uint64_t*)0x7fff001fee38 = 0x14044cd38;

    // 0x14044cd40: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0xcd;
    *(uint64_t*)0x7fff001feff8 = 0x14044cd44;

    // 0x7d08dd05468963aa: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t930;
    *(uint8_t*)0x7d08dd05468963aa = t930;

    // 0x7d08dd05468963ac: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t931;
    *(uint8_t*)0x7d08dd05468963aa = t931;

    // 0x7d08dd05468963ae: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t932;
    *(uint8_t*)0x7d08dd05468963aa = t932;

    // 0x7d08dd05468963b0: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t933;
    *(uint8_t*)0x7d08dd05468963aa = t933;

    // 0x7d08dd05468963b2: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t934;
    *(uint8_t*)0x7d08dd05468963aa = t934;

    // 0x7d08dd05468963b4: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t935;
    *(uint8_t*)0x7d08dd05468963aa = t935;

    // 0x7d08dd05468963b6: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t936;
    *(uint8_t*)0x7d08dd05468963aa = t936;

    // 0x7d08dd05468963b8: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t937;
    *(uint8_t*)0x7d08dd05468963aa = t937;

    // 0x7d08dd05468963ba: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t938;
    *(uint8_t*)0x7d08dd05468963aa = t938;

    // 0x7d08dd05468963bc: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t939;
    *(uint8_t*)0x7d08dd05468963aa = t939;

    // 0x7d08dd05468963be: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t940;
    *(uint8_t*)0x7d08dd05468963aa = t940;

    // 0x7d08dd05468963c0: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t941;
    *(uint8_t*)0x7d08dd05468963aa = t941;

    // 0x7d08dd05468963c2: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t942;
    *(uint8_t*)0x7d08dd05468963aa = t942;

    // 0x7d08dd05468963c4: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t943;
    *(uint8_t*)0x7d08dd05468963aa = t943;

    // 0x7d08dd05468963c6: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t944;
    *(uint8_t*)0x7d08dd05468963aa = t944;

    // 0x7d08dd05468963c8: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t945;
    *(uint8_t*)0x7d08dd05468963aa = t945;

    // 0x7d08dd05468963ca: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t946;
    *(uint8_t*)0x7d08dd05468963aa = t946;

    // 0x7d08dd05468963cc: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t947;
    *(uint8_t*)0x7d08dd05468963aa = t947;

    // 0x7d08dd05468963ce: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t948;
    *(uint8_t*)0x7d08dd05468963aa = t948;

    // 0x7d08dd05468963d0: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t949;
    *(uint8_t*)0x7d08dd05468963aa = t949;

    // 0x7d08dd05468963d2: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t950;
    *(uint8_t*)0x7d08dd05468963aa = t950;

    // 0x7d08dd05468963d4: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t951;
    *(uint8_t*)0x7d08dd05468963aa = t951;

    // 0x7d08dd05468963d6: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t952;
    *(uint8_t*)0x7d08dd05468963aa = t952;

    // 0x7d08dd05468963d8: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t953;
    *(uint8_t*)0x7d08dd05468963aa = t953;

    // 0x7d08dd05468963da: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t954;
    *(uint8_t*)0x7d08dd05468963aa = t954;

    // 0x7d08dd05468963dc: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t955;
    *(uint8_t*)0x7d08dd05468963aa = t955;

    // 0x7d08dd05468963de: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t956;
    *(uint8_t*)0x7d08dd05468963aa = t956;

    // 0x7d08dd05468963e0: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t957;
    *(uint8_t*)0x7d08dd05468963aa = t957;

    // 0x7d08dd05468963e2: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t958;
    *(uint8_t*)0x7d08dd05468963aa = t958;

    // 0x7d08dd05468963e4: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t959;
    *(uint8_t*)0x7d08dd05468963aa = t959;

    // 0x7d08dd05468963e6: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t960;
    *(uint8_t*)0x7d08dd05468963aa = t960;

    // 0x7d08dd05468963e8: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t961;
    *(uint8_t*)0x7d08dd05468963aa = t961;

    // 0x7d08dd05468963ea: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t962;
    *(uint8_t*)0x7d08dd05468963aa = t962;

    // 0x7d08dd05468963ec: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t963;
    *(uint8_t*)0x7d08dd05468963aa = t963;

    // 0x7d08dd05468963ee: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t964;
    *(uint8_t*)0x7d08dd05468963aa = t964;

    // 0x7d08dd05468963f0: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t965;
    *(uint8_t*)0x7d08dd05468963aa = t965;

    // 0x7d08dd05468963f2: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t966;
    *(uint8_t*)0x7d08dd05468963aa = t966;

    // 0x7d08dd05468963f4: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t967;
    *(uint8_t*)0x7d08dd05468963aa = t967;

    // 0x7d08dd05468963f6: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t968;
    *(uint8_t*)0x7d08dd05468963aa = t968;

    // 0x7d08dd05468963f8: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t969;
    *(uint8_t*)0x7d08dd05468963aa = t969;

    // 0x7d08dd05468963fa: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t970;
    *(uint8_t*)0x7d08dd05468963aa = t970;
```
