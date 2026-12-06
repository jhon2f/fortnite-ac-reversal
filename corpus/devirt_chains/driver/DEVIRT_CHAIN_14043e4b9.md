# Devirtualized pseudocode — chain driver_14043e4b9

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14043e4b9` |
| seed | `0x6f882bddbf5e03e2` |
| insns_emulated | `4000` |
| expected_insns | `5617` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140c00018` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3465 |
| raw mem_writes | 3346 |
| stmts after lifting | 6811 |
| constant-only writes before fold | 4657 |
| constant-only writes after fold  | 4657 |
| byte-stores coalesced | 357 |
| stmts killed by DCE | 3424 |
| CSE duplicate RHS avoided | 128 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0x1
   rcx = 0x1
   rdx = 0x1
   r12 = 0x25f675005930f156
   r13 = 0xb44b96f8c94fc005
   rsp = 0x7fff001fec98
   rip = 0x140c0001c
```

## CSE common sub-expressions

```
    t1 = (v3577 - v3590)
    t2 = (v7694 >> 0x2)
    t3 = zext<?>(v7703)
    t4 = (v7704 * v7675)
    t5 = zext<?>(v7727)
    t6 = zext<?>(v7781)
    t7 = zext<?>(v7786)
    t8 = zext<?>(v7794)
    t9 = zext<?>(v7806)
   t10 = zext<?>(v7816)
   t11 = zext<?>(v7825)
   t12 = zext<?>(v7834)
   t13 = zext<?>(v7837)
   t14 = zext<?>(v7846)
   t15 = zext<?>(v7853)
   t16 = zext<?>(v7861)
   t17 = zext<?>(v7869)
   t18 = zext<?>(v7939)
   t19 = zext<?>(v7942)
   t20 = zext<?>(v7952)
   t21 = zext<?>(v7976)
   t22 = zext<?>(v7979)
   t23 = zext<?>(v8021)
   t24 = concat(0x0, ((v8048 == 1) ? 0x1 : 0x0))
   t25 = zext<?>(v8083)
   t26 = zext<?>(v8091)
   t27 = zext<?>(v8105)
   t28 = zext<?>(v8114)
   t29 = concat(0x0, (((~(v8131) & ~(v8135)) == 1) ? 0x1 : 0x0))
   t30 = zext<?>(v8141)
   t31 = zext<?>(v8152)
   t32 = zext<?>(v8161)
   t33 = zext<?>(v8172)
   t34 = zext<?>(v8180)
   t35 = zext<?>(v8195)
   t36 = zext<?>(v8210)
   t37 = zext<?>(v8242)
   t38 = zext<?>(v8245)
   t39 = zext<?>(v8267)
   t40 = zext<?>(v8270)
   t41 = concat(extract<63:8>(v8246), extract<7:0>(v8245))
   t42 = concat(0x14, ((v8409 == 1) ? 0x1 : 0x0))
   t43 = concat(0x0, ((v8422 == 1) ? 0x1 : 0x0))
   t44 = zext<?>(v8426)
   t45 = zext<?>(v8434)
   t46 = concat(extract<63:8>(v8427), (extract<7:0>(v8426) | extract<7:0>((v8395 + v8395))))
   t47 = concat(0x0, (((v8048 == 1) ? 0x1 : 0x0) & ((v8422 == 1) ? 0x1 : 0x0)))
   t48 = concat(0x0, ((((v8048 == 1) ? 0x1 : 0x0) & ((v8422 == 1) ? 0x1 : 0x0)) | ((v8409 == 1) ? 0x1 : 0x0)))
   t49 = concat(extract<63:8>(v8427), ((extract<7:0>(v8426) | extract<7:0>((v8395 + v8395))) & 0xd))
   t50 = concat(0x14, (((~(v8467) & ~(v8471)) == 1) ? 0x1 : 0x0))
   t51 = zext<?>(v8475)
   t52 = zext<?>(v8483)
   t53 = concat(0x0, ((v8497 == 1) ? 0x1 : 0x0))
   t54 = concat(0x0, ((((~(v8131) & ~(v8135)) == 1) ? 0x1 : 0x0) & ((v8497 == 1) ? 0x1 : 0x0)))
   t55 = concat(0x0, (((((~(v8131) & ~(v8135)) == 1) ? 0x1 : 0x0) & ((v8497 == 1) ? 0x1 : 0x0)) | (((~(v8467) & ~(v8471)) == 1) ? 0x1 : 0x0)))
   t56 = concat(0x0, ((((((~(v8131) & ~(v8135)) == 1) ? 0x1 : 0x0) & ((v8497 == 1) ? 0x1 : 0x0)) | (((~(v8467) & ~(v8471)) == 1) ? 0x1 : 0x0)) + ((extract<7:0>(v8426) | extract<7:0>((v8395 + v8395))) & 0xd)))
   t57 = concat(0x0, (((((v8048 == 1) ? 0x1 : 0x0) & ((v8422 == 1) ? 0x1 : 0x0)) | ((v8409 == 1) ? 0x1 : 0x0)) + extract<7:0>(v8245)))
   t58 = concat(0x0, ((((((v8048 == 1) ? 0x1 : 0x0) & ((v8422 == 1) ? 0x1 : 0x0)) | ((v8409 == 1) ? 0x1 : 0x0)) + extract<7:0>(v8245)) - ((((((~(v8131) & ~(v8135)) == 1) ? 0x1 : 0x0) & ((v8497 == 1) ? 0x1 : 0x0)) | (((~(v8467) & ~(v8471)) == 1) ? 0x1 : 0x0)) + ((extract<7:0>(v8426) | extract<7:0>((v8395 + v8395))) & 0xd))))
   t59 = concat(0x0, (((((((v8048 == 1) ? 0x1 : 0x0) & ((v8422 == 1) ? 0x1 : 0x0)) | ((v8409 == 1) ? 0x1 : 0x0)) + extract<7:0>(v8245)) - ((((((~(v8131) & ~(v8135)) == 1) ? 0x1 : 0x0) & ((v8497 == 1) ? 0x1 : 0x0)) | (((~(v8467) & ~(v8471)) == 1) ? 0x1 : 0x0)) + ((extract<7:0>(v8426) | extract<7:0>((v8395 + v8395))) & 0xd))) + 0x26))
   t60 = zext<?>(v8548)
   t61 = zext<?>(v8551)
   t62 = zext<?>(v8563)
   t63 = zext<?>(v8571)
   t64 = zext<?>(v9361)
   t65 = zext<?>(v9376)
   t66 = (v11794 >> 0x2)
   t67 = zext<?>(v11803)
   t68 = (v11804 * v11786)
   t69 = zext<?>(v11834)
   t70 = zext<?>(v11863)
   t71 = zext<?>(v11868)
   t72 = zext<?>(v11883)
   t73 = zext<?>(v11895)
   t74 = zext<?>(v11903)
   t75 = zext<?>(v11912)
   t76 = zext<?>(v11921)
   t77 = zext<?>(v11924)
   t78 = zext<?>(v11933)
   t79 = zext<?>(v11940)
   t80 = zext<?>(v11948)
   t81 = zext<?>(v11956)
   t82 = zext<?>(v11964)
   t83 = zext<?>(v11967)
   t84 = zext<?>(v11977)
   t85 = zext<?>(v11994)
   t86 = zext<?>(v11999)
   t87 = concat(0x0, (((~(v12041) & ~(v12045)) == 1) ? 0x1 : 0x0))
   t88 = zext<?>(v12070)
   t89 = zext<?>(v12081)
   t90 = concat(0x0, ((v12113 == 1) ? 0x1 : 0x0))
   t91 = zext<?>(v12163)
   t92 = zext<?>(v12178)
   t93 = zext<?>(v12181)
   t94 = zext<?>(v12190)
   t95 = concat(0x0, (((~(v12207) & ~(v12211)) == 1) ? 0x1 : 0x0))
   t96 = zext<?>(v12217)
   t97 = zext<?>(v12228)
   t98 = zext<?>(v12237)
   t99 = zext<?>(v12248)
  t100 = zext<?>(v12256)
  t101 = zext<?>(v12277)
  t102 = zext<?>(v12280)
  t103 = zext<?>(v12301)
  t104 = zext<?>(v12304)
  t105 = concat(extract<63:8>(v12330), extract<7:0>(v12280))
  t106 = zext<?>(v12346)
  t107 = zext<?>(v12354)
  t108 = concat(0x0, (((~(v12373) & ~(v12377)) == 1) ? 0x1 : 0x0))
  t109 = zext<?>(v12381)
  t110 = concat(extract<63:8>(v12382), ((v12389 == 1) ? 0x1 : 0x0))
  t111 = concat(0x0, ((((~(v12041) & ~(v12045)) == 1) ? 0x1 : 0x0) & ((v12389 == 1) ? 0x1 : 0x0)))
  t112 = concat(0x0, (((((~(v12041) & ~(v12045)) == 1) ? 0x1 : 0x0) & ((v12389 == 1) ? 0x1 : 0x0)) | (((~(v12373) & ~(v12377)) == 1) ? 0x1 : 0x0)))
  t113 = concat(0x0, ((((((~(v12041) & ~(v12045)) == 1) ? 0x1 : 0x0) & ((v12389 == 1) ? 0x1 : 0x0)) | (((~(v12373) & ~(v12377)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v12280)))
  t114 = concat(0x0, ((v12420 == 1) ? 0x1 : 0x0))
  t115 = concat(0x0, (((v12113 == 1) ? 0x1 : 0x0) & ((v12420 == 1) ? 0x1 : 0x0)))
  t116 = concat(0x3, ((v12435 == 1) ? 0x1 : 0x0))
  t117 = concat(0x3, (((v12435 == 1) ? 0x1 : 0x0) | (((v12113 == 1) ? 0x1 : 0x0) & ((v12420 == 1) ? 0x1 : 0x0))))
  t118 = concat(extract<63:8>(v12330), 0x0)
  t119 = zext<?>(v12509)
  t120 = concat(extract<63:8>(v12510), (extract<7:0>((v12501 + v12501)) & 0x30))
  t121 = zext<?>(v12519)
  t122 = concat(extract<63:16>(v12520), (extract<15:0>(v12213) | extract<15:0>(v12190)))
  t123 = concat(extract<63:8>(v12191), ((v12527 == 1) ? 0x1 : 0x0))
  t124 = concat(0x0, ((((~(v12207) & ~(v12211)) == 1) ? 0x1 : 0x0) & ((v12527 == 1) ? 0x1 : 0x0)))
  t125 = concat(extract<63:8>(v12522), (((~(v12540) & ~(v12544)) == 1) ? 0x1 : 0x0))
  t126 = concat(extract<63:8>(v12522), ((((~(v12540) & ~(v12544)) == 1) ? 0x1 : 0x0) | ((((~(v12207) & ~(v12211)) == 1) ? 0x1 : 0x0) & ((v12527 == 1) ? 0x1 : 0x0))))
  t127 = concat(extract<63:8>(v12522), (((((~(v12540) & ~(v12544)) == 1) ? 0x1 : 0x0) | ((((~(v12207) & ~(v12211)) == 1) ? 0x1 : 0x0) & ((v12527 == 1) ? 0x1 : 0x0))) | (extract<7:0>((v12501 + v12501)) & 0x30)))
  t128 = concat(0x0, (((((((~(v12041) & ~(v12045)) == 1) ? 0x1 : 0x0) & ((v12389 == 1) ? 0x1 : 0x0)) | (((~(v12373) & ~(v12377)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v12280)) + (((v12435 == 1) ? 0x1 : 0x0) | (((v12113 == 1) ? 0x1 : 0x0) & ((v12420 == 1) ? 0x1 : 0x0)))))
  t129 = concat(0x0, ((((((((~(v12041) & ~(v12045)) == 1) ? 0x1 : 0x0) & ((v12389 == 1) ? 0x1 : 0x0)) | (((~(v12373) & ~(v12377)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v12280)) + (((v12435 == 1) ? 0x1 : 0x0) | (((v12113 == 1) ? 0x1 : 0x0) & ((v12420 == 1) ? 0x1 : 0x0)))) - (((((~(v12540) & ~(v12544)) == 1) ? 0x1 : 0x0) | ((((~(v12207) & ~(v12211)) == 1) ? 0x1 : 0x0) & ((v12527 == 1) ? 0x1 : 0x0))) | (extract<7:0>((v12501 + v12501)) & 0x30))))
  t130 = concat(0x0, (((((((((~(v12041) & ~(v12045)) == 1) ? 0x1 : 0x0) & ((v12389 == 1) ? 0x1 : 0x0)) | (((~(v12373) & ~(v12377)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v12280)) + (((v12435 == 1) ? 0x1 : 0x0) | (((v12113 == 1) ? 0x1 : 0x0) & ((v12420 == 1) ? 0x1 : 0x0)))) - (((((~(v12540) & ~(v12544)) == 1) ? 0x1 : 0x0) | ((((~(v12207) & ~(v12211)) == 1) ? 0x1 : 0x0) & ((v12527 == 1) ? 0x1 : 0x0))) | (extract<7:0>((v12501 + v12501)) & 0x30))) + 0x38))
  t131 = zext<?>(v12604)
  t132 = zext<?>(v12607)
  t133 = zext<?>(v12617)
  t134 = zext<?>(v12625)
  t135 = zext<?>(v12635)
  t136 = zext<?>(v12648)
  t137 = (v12678 >> 0x21)
  t138 = (0x50 + v12676)
  t139 = (v12687 & v12689)
  t140 = zext<?>(v12706)
  t141 = (v12707 << 0x21)
  t142 = (v12691 - v12722)
  t143 = (v12724 + v12715)
  t144 = (v12756 - v12742)
  t145 = (v12742 + v12722)
  t146 = (v12782 - v12722)
  t147 = (v12748 - v12792)
  t148 = (v12804 + v12722)
  t149 = zext<?>(v13706)
  t150 = zext<?>(v13756)
  t151 = zext<?>(v13764)
  t152 = zext<?>(v13783)
  t153 = zext<?>(v13794)
  t154 = zext<?>(v13981)
  t155 = zext<?>(v14028)
  t156 = zext<?>(v14047)
  t157 = zext<?>(v14062)
  t158 = concat(0x0, (((~(v15024) & ~(v15028)) == 1) ? 0x1 : 0x0))
  t159 = zext<?>(v15389)
  t160 = zext<?>(v15420)
  t161 = zext<?>(v15704)
  t162 = concat(extract<63:16>(v15733), (extract<15:0>(v15389) + zext<?>(v15727)))
  t163 = concat(0x0, (((~(v15754) & ~(v15758)) == 1) ? 0x1 : 0x0))
  t164 = zext<?>(v15769)
  t165 = zext<?>(v15777)
  t166 = zext<?>(v15780)
  t167 = zext<?>(v15795)
  t168 = zext<?>(v15806)
  t169 = zext<?>(v15815)
  t170 = zext<?>(v15826)
  t171 = zext<?>(v15834)
  t172 = zext<?>(v15880)
  t173 = zext<?>(v15895)
  t174 = concat(extract<63:8>(v15750), 0x0)
  t175 = concat(extract<63:8>(v15750), 0x1)
  t176 = concat(extract<63:8>(v16988), (((~(v16992) & ~(v16996)) == 1) ? 0x1 : 0x0))
  t177 = zext<?>(v17000)
  t178 = concat(extract<63:8>(v17005), ((v17018 == 1) ? 0x1 : 0x0))
  t179 = concat(extract<63:8>(v17001), ((((~(v15024) & ~(v15028)) == 1) ? 0x1 : 0x0) & ((v17018 == 1) ? 0x1 : 0x0)))
  t180 = concat(extract<63:8>(v17001), (((((~(v15024) & ~(v15028)) == 1) ? 0x1 : 0x0) & ((v17018 == 1) ? 0x1 : 0x0)) | (((~(v16992) & ~(v16996)) == 1) ? 0x1 : 0x0)))
  t181 = concat(extract<63:8>(v17255), extract<7:0>(v12280))
  t182 = concat(extract<63:8>(v17255), (extract<7:0>(v12280) + v17040))
  t183 = zext<?>(v17663)
  t184 = zext<?>(v17668)
  t185 = zext<?>(v17677)
  t186 = concat(extract<63:8>(v17678), ((v17691 == 1) ? 0x1 : 0x0))
  t187 = concat(extract<63:8>(v17664), ((((~(v15754) & ~(v15758)) == 1) ? 0x1 : 0x0) & ((v17691 == 1) ? 0x1 : 0x0)))
  t188 = concat(extract<63:8>(v17678), (((~(v17706) & ~(v17710)) == 1) ? 0x1 : 0x0))
  t189 = concat(extract<63:8>(v17678), ((((~(v17706) & ~(v17710)) == 1) ? 0x1 : 0x0) | ((((~(v15754) & ~(v15758)) == 1) ? 0x1 : 0x0) & ((v17691 == 1) ? 0x1 : 0x0))))
  t190 = zext<?>(v17741)
  t191 = zext<?>(v17749)
  t192 = concat(extract<63:8>(v17742), (extract<7:0>(v17741) | extract<7:0>((v17729 + v17729))))
  t193 = concat(extract<63:8>(v17742), ((extract<7:0>(v17741) | extract<7:0>((v17729 + v17729))) & 0x1b))
  t194 = concat(extract<63:8>(v17742), (((extract<7:0>(v17741) | extract<7:0>((v17729 + v17729))) & 0x1b) + ((((~(v17706) & ~(v17710)) == 1) ? 0x1 : 0x0) | ((((~(v15754) & ~(v15758)) == 1) ? 0x1 : 0x0) & ((v17691 == 1) ? 0x1 : 0x0)))))
  t195 = concat(extract<63:8>(v17255), ((extract<7:0>(v12280) + v17040) + zext<?>(v17776)))
  t196 = concat(extract<63:8>(v17255), (((extract<7:0>(v12280) + v17040) + zext<?>(v17776)) - (((extract<7:0>(v17741) | extract<7:0>((v17729 + v17729))) & 0x1b) + ((((~(v17706) & ~(v17710)) == 1) ? 0x1 : 0x0) | ((((~(v15754) & ~(v15758)) == 1) ? 0x1 : 0x0) & ((v17691 == 1) ? 0x1 : 0x0))))))
  t197 = zext<?>(v17802)
  t198 = concat(extract<63:8>(v17255), ((((extract<7:0>(v12280) + v17040) + zext<?>(v17776)) - (((extract<7:0>(v17741) | extract<7:0>((v17729 + v17729))) & 0x1b) + ((((~(v17706) & ~(v17710)) == 1) ? 0x1 : 0x0) | ((((~(v15754) & ~(v15758)) == 1) ? 0x1 : 0x0) & ((v17691 == 1) ? 0x1 : 0x0))))) + 0xd))
  t199 = zext<?>(v17819)
  t200 = zext<?>(v17822)
  t201 = zext<?>(v17830)
  t202 = zext<?>(v19242)
  t203 = zext<?>(v19336)
  t204 = (v19324 + v19334)
  t205 = (v19337 + v19337)
  t206 = (v19344 - v19352)
  t207 = zext<?>(v19368)
  t208 = zext<?>(v19371)
  t209 = (v19372 + v19372)
  t210 = -(v19379)
  t211 = (v19360 + v19387)
  t212 = (v19395 + 0x121bf95)
  t213 = (v19411 & v19413)
  t214 = (v19403 & v19422)
  t215 = (v19424 | v19415)
  t216 = (v19438 * v19431)
  t217 = (v19444 * v19431)
  t218 = (v19446 + v19413)
  t219 = (v19594 + v19586)
  t220 = (v19440 + v19608)
  t221 = (v19733 * v19727)
  t222 = (v19729 + v19586)
  t223 = (v19735 + v19586)
  t224 = (v19739 - v19604)
  t225 = (v19747 - v19604)
  t226 = (v19578 - v19608)
  t227 = (v19616 + v19781)
  t228 = (v19763 - v19781)
  t229 = (v19771 - v19781)
  t230 = (v19785 + v19811)
  t231 = (v19801 - v19811)
  t232 = (v19858 >> 0x2)
  t233 = (v19877 * v19860)
  t234 = (v19879 - v19856)
  t235 = (v19875 * v19856)
  t236 = (v19897 - v19893)
  t237 = (v19909 + v19893)
  t238 = (v19883 + v19913)
  t239 = -(v19913)
  t240 = zext<?>(v19949)
  t241 = zext<?>(v19999)
  t242 = (v20000 + v20000)
  t243 = (v19974 + v20017)
  t244 = (v20027 - v20007)
  t245 = (v20015 & v20037)
  t246 = (v20046 & v20037)
  t247 = (v20019 >> 0x1)
  t248 = concat(0x0, ((v20071 == 1) ? 0x1 : 0x0))
  t249 = (v20029 & v20037)
  t250 = concat(0x0, (((~(v20095) & ~(v20099)) == 1) ? 0x1 : 0x0))
  t251 = zext<?>(v20124)
  t252 = zext<?>(v20141)
  t253 = (v20142 << 0x21)
  t254 = (v20150 | v20079)
  t255 = (v20166 * v20157)
  t256 = (v20168 - v20172)
  t257 = (v20164 * v20172)
  t258 = (v20186 - v20182)
  t259 = (v20198 + v20182)
  t260 = (v20172 + v20202)
  t261 = -(v20202)
  t262 = (v20757 >> 0x2a)
  t263 = (v20785 * v20759)
  t264 = (v20791 * v20759)
  t265 = (v20793 + v20755)
  t266 = (v20805 - v20244)
  t267 = (v20807 + v20815)
  t268 = (v20990 + v20787)
  t269 = (v21017 - v20885)
  t270 = (v21045 + v21033)
  t271 = (v23159 * v21613)
  t272 = (v23167 ^ v23165)
  t273 = (v23171 * v23165)
  t274 = (v23182 >> 0x3c)
  t275 = (v23191 >> 0x20)
  t276 = (v23193 >> (zext<64>(extract<7:0>(v23184)) & 0x3f))
  t277 = (v23200 ^ v23178)
  t278 = (v23218 ^ v23216)
  t279 = (v23220 * v23216)
  t280 = (v23231 >> 0x3c)
  t281 = (v23240 >> 0x20)
  t282 = (v23242 >> (zext<64>(extract<7:0>(v23233)) & 0x3f))
  t283 = (v23214 * v23165)
  t284 = (v23249 ^ v23227)
  t285 = (v23260 * v23216)
  t286 = (v23273 ^ v23271)
  t287 = (v23277 * v23271)
  t288 = (v23288 >> 0x3c)
  t289 = (v23297 >> 0x20)
  t290 = (v23299 >> (zext<64>(extract<7:0>(v23290)) & 0x3f))
  t291 = (v23306 ^ v23284)
  t292 = (v23313 * v23271)
  t293 = (v23320 ^ v23267)
  t294 = (v23331 ^ v23324)
  t295 = (v23342 ^ v23340)
  t296 = (v23355 * v23340)
  t297 = (v23366 >> 0x3c)
  t298 = (v23375 >> 0x20)
  t299 = (v23377 >> (zext<64>(extract<7:0>(v23368)) & 0x3f))
  t300 = (v23384 ^ v23362)
  t301 = (v23391 * v23340)
  t302 = (v23398 ^ v23267)
  t303 = (v23409 ^ v23402)
  t304 = (v23256 ^ v23267)
  t305 = (v23436 + v23418)
  t306 = (v23411 | v23333)
  t307 = concat(0x0, ((v23458 == 1) ? 0x1 : 0x0))
  t308 = (v23464 ^ v23462)
  t309 = (v23466 * v23462)
  t310 = (v23477 >> 0x3c)
  t311 = (v23486 >> 0x20)
  t312 = (v23488 >> (zext<64>(extract<7:0>(v23479)) & 0x3f))
  t313 = (v23495 ^ v23473)
  t314 = (v23502 * v23462)
  t315 = (v23509 ^ v23267)
  t316 = concat(0x0, ((v23528 == 1) ? 0x1 : 0x0))
  t317 = zext<?>(v23534)
  t318 = (v23438 * v23542)
  t319 = (v23628 - v23624)
  t320 = (v23638 + v23630)
  t321 = (v23656 ^ v23652)
  t322 = (v23658 * v23652)
  t323 = (v23669 >> 0x3c)
  t324 = (v23678 >> 0x20)
  t325 = (v23680 >> (zext<64>(extract<7:0>(v23671)) & 0x3f))
  t326 = (v23687 ^ v23665)
  t327 = (v23702 * v23652)
  t328 = (v23715 ^ v23713)
  t329 = (v23717 * v23713)
  t330 = (v23728 >> 0x3c)
  t331 = (v23737 >> 0x20)
  t332 = (v23739 >> (zext<64>(extract<7:0>(v23730)) & 0x3f))
  t333 = (v23746 ^ v23724)
  t334 = (v23753 * v23713)
  t335 = (v23760 ^ v23709)
  t336 = (v23771 ^ v23764)
  t337 = (v23782 ^ v23780)
  t338 = (v23784 * v23780)
  t339 = (v23795 >> 0x3c)
  t340 = (v23804 >> 0x20)
  t341 = (v23806 >> (zext<64>(extract<7:0>(v23797)) & 0x3f))
  t342 = (v23813 ^ v23791)
  t343 = (v23820 * v23780)
  t344 = (v23827 ^ v23709)
  t345 = (v23840 ^ v23838)
  t346 = (v23844 * v23838)
  t347 = (v23855 >> 0x3c)
  t348 = (v23864 >> 0x20)
  t349 = (v23866 >> (zext<64>(extract<7:0>(v23857)) & 0x3f))
  t350 = (v23880 ^ v23831)
  t351 = (v23882 | v23773)
  t352 = (v23873 ^ v23851)
  t353 = (v23896 * v23838)
  t354 = (v23903 ^ v23709)
  t355 = (v23914 ^ v23907)
  t356 = (v23958 - v23694)
  t357 = (v23916 | v23889)
  t358 = concat(0x0, ((v23977 == 1) ? 0x1 : 0x0))
  t359 = zext<?>(v23983)
  t360 = (v24006 ^ v24004)
  t361 = (v24008 * v24004)
  t362 = (v24019 >> 0x3c)
  t363 = (v24028 >> 0x20)
  t364 = (v24030 >> (zext<64>(extract<7:0>(v24021)) & 0x3f))
  t365 = (v24037 ^ v24015)
  t366 = (v24044 * v24004)
  t367 = (v24051 ^ v23709)
  t368 = (v24073 - v23694)
  t369 = (v24075 - v23968)
  t370 = (v24091 + v24083)
  t371 = (v24093 * v23991)
  t372 = (v24170 + v23968)
  t373 = (v24185 + v23694)
  t374 = (v24200 - v24198)
  t375 = extract<63:56>(v2048)
  t376 = extract<55:48>(v2048)
  t377 = extract<47:40>(v2048)
  t378 = extract<39:32>(v2048)
  t379 = extract<31:24>(v2048)
  t380 = extract<23:16>(v2048)
  t381 = extract<15:8>(v2048)
  t382 = extract<63:56>(v2050)
  t383 = extract<55:48>(v2050)
  t384 = extract<47:40>(v2050)
  t385 = extract<39:32>(v2050)
  t386 = extract<31:24>(v2050)
  t387 = extract<23:16>(v2050)
  t388 = extract<15:8>(v2050)
  t389 = extract<63:56>(v2054)
  t390 = extract<55:48>(v2054)
  t391 = extract<47:40>(v2054)
  t392 = extract<39:32>(v2054)
  t393 = extract<31:24>(v2054)
  t394 = extract<23:16>(v2054)
  t395 = extract<15:8>(v2054)
  t396 = extract<63:56>(v2058)
  t397 = extract<55:48>(v2058)
  t398 = extract<47:40>(v2058)
  t399 = extract<39:32>(v2058)
  t400 = extract<31:24>(v2058)
  t401 = extract<23:16>(v2058)
  t402 = extract<15:8>(v2058)
  t403 = extract<63:56>(v2056)
  t404 = extract<55:48>(v2056)
  t405 = extract<47:40>(v2056)
  t406 = extract<39:32>(v2056)
  t407 = extract<31:24>(v2056)
  t408 = extract<23:16>(v2056)
  t409 = extract<15:8>(v2056)
  t410 = extract<63:56>(v2051)
  t411 = extract<55:48>(v2051)
  t412 = extract<47:40>(v2051)
  t413 = extract<39:32>(v2051)
  t414 = extract<31:24>(v2051)
  t415 = extract<23:16>(v2051)
  t416 = extract<15:8>(v2051)
  t417 = extract<63:56>(v2053)
  t418 = extract<55:48>(v2053)
  t419 = extract<47:40>(v2053)
  t420 = extract<39:32>(v2053)
  t421 = extract<31:24>(v2053)
  t422 = extract<23:16>(v2053)
  t423 = extract<15:8>(v2053)
  t424 = extract<63:56>(v2055)
  t425 = extract<55:48>(v2055)
  t426 = extract<47:40>(v2055)
  t427 = extract<39:32>(v2055)
  t428 = extract<31:24>(v2055)
  t429 = extract<23:16>(v2055)
  t430 = extract<15:8>(v2055)
  t431 = extract<63:56>(v2057)
  t432 = extract<55:48>(v2057)
  t433 = extract<47:40>(v2057)
  t434 = extract<39:32>(v2057)
  t435 = extract<31:24>(v2057)
  t436 = extract<23:16>(v2057)
  t437 = extract<15:8>(v2057)
  t438 = extract<63:56>(v2403)
  t439 = extract<55:48>(v2403)
  t440 = extract<47:40>(v2403)
  t441 = extract<39:32>(v2403)
  t442 = extract<31:24>(v2403)
  t443 = extract<23:16>(v2403)
  t444 = extract<15:8>(v2403)
  t445 = extract<63:56>(v2059)
  t446 = extract<55:48>(v2059)
  t447 = extract<47:40>(v2059)
  t448 = extract<39:32>(v2059)
  t449 = extract<31:24>(v2059)
  t450 = extract<23:16>(v2059)
  t451 = extract<15:8>(v2059)
  t452 = extract<63:56>(v2049)
  t453 = extract<55:48>(v2049)
  t454 = extract<47:40>(v2049)
  t455 = extract<39:32>(v2049)
  t456 = extract<31:24>(v2049)
  t457 = extract<23:16>(v2049)
  t458 = extract<15:8>(v2049)
  t459 = extract<63:56>(v3577)
  t460 = extract<55:48>(v3577)
  t461 = extract<47:40>(v3577)
  t462 = extract<39:32>(v3577)
  t463 = extract<31:24>(v3577)
  t464 = extract<23:16>(v3577)
  t465 = extract<15:8>(v3577)
  t466 = extract<63:56>(v4469)
  t467 = extract<55:48>(v4469)
  t468 = extract<47:40>(v4469)
  t469 = extract<39:32>(v4469)
  t470 = extract<31:24>(v4469)
  t471 = extract<23:16>(v4469)
  t472 = extract<15:8>(v4469)
  t473 = extract<63:56>(v4482)
  t474 = extract<55:48>(v4482)
  t475 = extract<47:40>(v4482)
  t476 = extract<39:32>(v4482)
  t477 = extract<31:24>(v4482)
  t478 = extract<23:16>(v4482)
  t479 = extract<15:8>(v4482)
  t480 = extract<63:56>(v4495)
  t481 = extract<55:48>(v4495)
  t482 = extract<47:40>(v4495)
  t483 = extract<39:32>(v4495)
  t484 = extract<31:24>(v4495)
  t485 = extract<23:16>(v4495)
  t486 = extract<15:8>(v4495)
  t487 = extract<63:56>(v4521)
  t488 = extract<55:48>(v4521)
  t489 = extract<47:40>(v4521)
  t490 = extract<39:32>(v4521)
  t491 = extract<31:24>(v4521)
  t492 = extract<23:16>(v4521)
  t493 = extract<15:8>(v4521)
  t494 = extract<63:56>(v4534)
  t495 = extract<55:48>(v4534)
  t496 = extract<47:40>(v4534)
  t497 = extract<39:32>(v4534)
  t498 = extract<31:24>(v4534)
  t499 = extract<23:16>(v4534)
  t500 = extract<15:8>(v4534)
  t501 = extract<63:56>(v4547)
  t502 = extract<55:48>(v4547)
  t503 = extract<47:40>(v4547)
  t504 = extract<39:32>(v4547)
  t505 = extract<31:24>(v4547)
  t506 = extract<23:16>(v4547)
  t507 = extract<15:8>(v4547)
  t508 = extract<31:0>(v7696)
  t509 = extract<31:0>(v7706)
  t510 = (v7781 & 0x1fff)
  t511 = (v7727 & 0x1fff)
  t512 = (v7727 & 0x940)
  t513 = (v7806 + v7806)
  t514 = -(v7816)
  t515 = extract<31:0>((v7732 + v7826))
  t516 = (v7834 + 0x940)
  t517 = extract<31:0>((v7732 + v7814))
  t518 = (v7846 & 0x1fff)
  t519 = (v7837 & 0x1fff)
  t520 = extract<63:56>(v7784)
  t521 = extract<55:48>(v7784)
  t522 = extract<47:40>(v7784)
  t523 = extract<39:32>(v7784)
  t524 = extract<31:24>(v7784)
  t525 = extract<23:16>(v7784)
  t526 = extract<15:8>(v7784)
  t527 = extract<31:0>(v7926)
  t528 = (v7939 >> 0xd)
  t529 = (v7942 & 0x1fff)
  t530 = (v7976 >> 0xc)
  t531 = (v7861 - 0x940)
  t532 = extract<31:0>((v8073 + v8054))
  t533 = extract<63:56>(v8092)
  t534 = extract<55:48>(v8092)
  t535 = extract<47:40>(v8092)
  t536 = extract<39:32>(v8092)
  t537 = extract<31:24>((v8073 + v8054))
  t538 = extract<23:16>((v8073 + v8054))
  t539 = extract<15:8>((v8073 + v8054))
  t540 = (v7942 + v7942)
  t541 = (v8105 & 0x97c)
  t542 = (extract<15:0>(v7869) - extract<15:0>(v7861))
  t543 = (0x14be + v8091)
  t544 = (v8141 - extract<31:0>(v8137))
  t545 = (v8152 - v8114)
  t546 = (v8161 << 0xd)
  t547 = (v8172 | v7869)
  t548 = extract<31:24>(v8180)
  t549 = extract<23:16>(v8180)
  t550 = extract<15:8>(v8180)
  t551 = (v8141 & 0x1fff)
  t552 = extract<31:24>(v8195)
  t553 = extract<23:16>(v8195)
  t554 = extract<15:8>(v8195)
  t555 = (v8161 & 0x1fff)
  t556 = extract<31:0>(v8240)
  t557 = (v8242 >> 0x1a)
  t558 = (v8267 >> 0x19)
  t559 = (v8195 - 0x14be)
  t560 = (extract<31:0>((v8073 + v8054)) & 0x1fff)
  t561 = (v8083 >> 0xc)
  t562 = extract<31:0>((v8395 + v8395))
  t563 = (extract<15:0>(v8210) - extract<15:0>(v8195))
  t564 = (v8114 | extract<31:0>(v8137))
  t565 = -(v8475)
  t566 = (v8483 & 0x1fff)
  t567 = (((((((v8048 == 1) ? 0x1 : 0x0) & ((v8422 == 1) ? 0x1 : 0x0)) | ((v8409 == 1) ? 0x1 : 0x0)) + extract<7:0>(v8245)) - ((((((~(v8131) & ~(v8135)) == 1) ? 0x1 : 0x0) & ((v8497 == 1) ? 0x1 : 0x0)) | (((~(v8467) & ~(v8471)) == 1) ? 0x1 : 0x0)) + ((extract<7:0>(v8426) | extract<7:0>((v8395 + v8395))) & 0xd))) + 0x26)
  t568 = zext<?>(v8547)
  t569 = (v8548 << 0x1a)
  t570 = (v8180 & 0x3ffffff)
  t571 = (v8563 | v8551)
  t572 = extract<31:24>(v8571)
  t573 = extract<23:16>(v8571)
  t574 = extract<15:8>(v8571)
  t575 = (0xe4243f6c - v8571)
  t576 = (v9361 + v8571)
  t577 = extract<31:24>(v9376)
  t578 = extract<23:16>(v9376)
  t579 = extract<15:8>(v9376)
  t580 = extract<31:0>(v11796)
  t581 = extract<31:0>(v11806)
  t582 = extract<31:0>(v11843)
  t583 = (v11863 & 0x1fff)
  t584 = extract<31:24>(v11868)
  t585 = extract<23:16>(v11868)
  t586 = extract<15:8>(v11868)
  t587 = (v11834 & 0x1fff)
  t588 = (v11834 & 0x536)
  t589 = (v11895 + v11895)
  t590 = -(v11903)
  t591 = extract<31:0>((v11855 + v11913))
  t592 = (v11921 + 0x536)
  t593 = extract<31:0>((v11855 + v11891))
  t594 = (v11933 & 0x1fff)
  t595 = (v11924 & 0x1fff)
  t596 = (v11964 >> 0xd)
  t597 = (v11967 & 0x1fff)
  t598 = extract<31:24>(v11977)
  t599 = extract<23:16>(v11977)
  t600 = extract<15:8>(v11977)
  t601 = extract<7:0>(v11977)
  t602 = (v11994 >> 0xc)
  t603 = extract<31:24>(v11999)
  t604 = extract<23:16>(v11999)
  t605 = extract<15:8>(v11999)
  t606 = extract<7:0>(v11999)
  t607 = -(extract<15:0>(v11883))
  t608 = extract<63:56>(v11968)
  t609 = extract<55:48>(v11968)
  t610 = extract<47:40>(v11968)
  t611 = extract<39:32>(v11968)
  t612 = extract<31:24>(v11967)
  t613 = extract<23:16>(v11967)
  t614 = extract<15:8>(v11967)
  t615 = (v11967 + extract<31:0>(v12047))
  t616 = (v12070 & 0x1fff)
  t617 = extract<31:24>(v12081)
  t618 = extract<23:16>(v12081)
  t619 = extract<15:8>(v12081)
  t620 = (v11948 - 0x536)
  t621 = extract<31:24>(v12163)
  t622 = extract<23:16>(v12163)
  t623 = extract<15:8>(v12163)
  t624 = extract<31:0>((v12153 + v12119))
  t625 = (v12070 + v12070)
  t626 = (v12181 & 0x60c)
  t627 = (extract<15:0>(v11956) - extract<15:0>(v11948))
  t628 = (0x306 + v12178)
  t629 = (v12217 - extract<31:0>(v12213))
  t630 = (v12228 - v12190)
  t631 = (v12237 << 0xd)
  t632 = (v12248 | v11956)
  t633 = extract<63:56>(v11997)
  t634 = extract<55:48>(v11997)
  t635 = extract<47:40>(v11997)
  t636 = extract<39:32>(v11997)
  t637 = extract<31:24>(v11997)
  t638 = extract<23:16>(v11997)
  t639 = extract<15:8>(v11997)
  t640 = extract<31:0>(v12264)
  t641 = (v12277 >> 0x1a)
  t642 = extract<63:56>(v12281)
  t643 = extract<55:48>(v12281)
  t644 = extract<47:40>(v12281)
  t645 = extract<39:32>(v12281)
  t646 = extract<31:24>(v12280)
  t647 = extract<23:16>(v12280)
  t648 = extract<15:8>(v12280)
  t649 = (v12301 >> 0x19)
  t650 = extract<31:24>(v12304)
  t651 = extract<23:16>(v12304)
  t652 = extract<15:8>(v12304)
  t653 = extract<7:0>(v12304)
  t654 = (v12217 & 0x1fff)
  t655 = (v12237 & 0x1fff)
  t656 = extract<31:24>(v12354)
  t657 = extract<23:16>(v12354)
  t658 = extract<15:8>(v12354)
  t659 = -(extract<15:0>(v12081))
  t660 = extract<31:0>((v12047 + v11968))
  t661 = (v12381 & 0x1fff)
  t662 = (v12178 & 0x1fff)
  t663 = (v12346 - 0x306)
  t664 = extract<31:0>((v12501 + v12501))
  t665 = extract<31:0>(v12213)
  t666 = (extract<15:0>(v12354) - extract<15:0>(v12346))
  t667 = (((((((((~(v12041) & ~(v12045)) == 1) ? 0x1 : 0x0) & ((v12389 == 1) ? 0x1 : 0x0)) | (((~(v12373) & ~(v12377)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v12280)) + (((v12435 == 1) ? 0x1 : 0x0) | (((v12113 == 1) ? 0x1 : 0x0) & ((v12420 == 1) ? 0x1 : 0x0)))) - (((((~(v12540) & ~(v12544)) == 1) ? 0x1 : 0x0) | ((((~(v12207) & ~(v12211)) == 1) ? 0x1 : 0x0) & ((v12527 == 1) ? 0x1 : 0x0))) | (extract<7:0>((v12501 + v12501)) & 0x30))) + 0x38)
  t668 = zext<?>(v12603)
  t669 = (v12604 << 0x1a)
  t670 = (v12256 & 0x3ffffff)
  t671 = (v12617 | v12607)
  t672 = (v12625 - 0x84ffd104)
  t673 = (v12635 + 0x84ffd104)
  t674 = extract<31:24>(v12648)
  t675 = extract<23:16>(v12648)
  t676 = extract<15:8>(v12648)
  t677 = (v12691 - 0x50)
  t678 = (extract<31:0>(v12680) + zext<?>(v12700))
  t679 = extract<63:56>(v12806)
  t680 = extract<55:48>(v12806)
  t681 = extract<47:40>(v12806)
  t682 = extract<39:32>(v12806)
  t683 = extract<31:24>(v12806)
  t684 = extract<23:16>(v12806)
  t685 = extract<15:8>(v12806)
  t686 = extract<63:56>(v12933)
  t687 = extract<55:48>(v12933)
  t688 = extract<47:40>(v12933)
  t689 = extract<39:32>(v12933)
  t690 = extract<31:24>(v12933)
  t691 = extract<23:16>(v12933)
  t692 = extract<15:8>(v12933)
  t693 = extract<31:0>(v13704)
  t694 = (v13706 & 0x729)
  t695 = (v13756 + v13756)
  t696 = (v13706 + 0x1729)
  t697 = (v13783 - v13764)
  t698 = (v13706 & 0x1fff)
  t699 = extract<31:24>(v13981)
  t700 = extract<23:16>(v13981)
  t701 = extract<15:8>(v13981)
  t702 = extract<63:56>(v14029)
  t703 = extract<55:48>(v14029)
  t704 = extract<47:40>(v14029)
  t705 = extract<39:32>(v14029)
  t706 = extract<31:24>(v14028)
  t707 = extract<23:16>(v14028)
  t708 = extract<15:8>(v14028)
  t709 = (v13783 & 0x1fff)
  t710 = extract<31:24>(v14047)
  t711 = extract<23:16>(v14047)
  t712 = extract<15:8>(v14047)
  t713 = extract<7:0>(v14047)
  t714 = (v13794 & 0x1fff)
  t715 = extract<31:24>(v14062)
  t716 = extract<23:16>(v14062)
  t717 = extract<15:8>(v14062)
  t718 = extract<7:0>(v14062)
  t719 = (extract<15:0>(v11868) - extract<15:0>(v13981))
  t720 = extract<31:0>(v15030)
  t721 = (v11967 + extract<31:0>(v15030))
  t722 = (v15389 & 0x1fff)
  t723 = extract<31:24>(v15420)
  t724 = extract<23:16>(v15420)
  t725 = extract<15:8>(v15420)
  t726 = extract<31:24>(v15704)
  t727 = extract<23:16>(v15704)
  t728 = extract<15:8>(v15704)
  t729 = (extract<15:0>(v14047) - extract<15:0>(v14028))
  t730 = (extract<15:0>(v14062) - extract<15:0>(v14047))
  t731 = extract<31:0>(v15760)
  t732 = (v14028 >> 0xc)
  t733 = extract<31:0>((v15770 + (v15694 * 0x2)))
  t734 = (v15777 & 0x1ad7)
  t735 = extract<31:24>(v15780)
  t736 = extract<23:16>(v15780)
  t737 = extract<15:8>(v15780)
  t738 = (extract<31:0>(v15735) + 0x1d6b)
  t739 = (v15795 - extract<31:0>(v15760))
  t740 = (v15806 - v15780)
  t741 = (v15815 << 0xd)
  t742 = (v15826 | v14062)
  t743 = extract<31:24>(v15834)
  t744 = extract<23:16>(v15834)
  t745 = extract<15:8>(v15834)
  t746 = extract<7:0>(v15834)
  t747 = (v15795 & 0x1fff)
  t748 = extract<31:24>(v15880)
  t749 = extract<23:16>(v15880)
  t750 = extract<15:8>(v15880)
  t751 = (v15815 & 0x1fff)
  t752 = extract<31:24>(v15895)
  t753 = extract<23:16>(v15895)
  t754 = extract<15:8>(v15895)
  t755 = (extract<15:0>(v11977) - extract<15:0>(v15420))
  t756 = (v17000 & 0x1fff)
  t757 = extract<31:0>(v17029)
  t758 = (v15780 + v17663)
  t759 = -(v17668)
  t760 = (v17677 & 0x1fff)
  t761 = (extract<15:0>(v15895) - extract<15:0>(v15880))
  t762 = (v15704 >> 0xc)
  t763 = extract<31:0>((v17729 + v17729))
  t764 = (extract<15:0>(v15880) - extract<15:0>(v15704))
  t765 = (v15834 & 0x3ffffff)
  t766 = ((((extract<7:0>(v12280) + v17040) + zext<?>(v17776)) - (((extract<7:0>(v17741) | extract<7:0>((v17729 + v17729))) & 0x1b) + ((((~(v17706) & ~(v17710)) == 1) ? 0x1 : 0x0) | ((((~(v15754) & ~(v15758)) == 1) ? 0x1 : 0x0) & ((v17691 == 1) ? 0x1 : 0x0))))) + 0xd)
  t767 = zext<?>(v17818)
  t768 = (v17819 << 0x1a)
  t769 = (v17802 | v17822)
  t770 = extract<31:24>(v17830)
  t771 = extract<23:16>(v17830)
  t772 = extract<15:8>(v17830)
  t773 = extract<63:56>(v19022)
  t774 = extract<55:48>(v19022)
  t775 = extract<47:40>(v19022)
  t776 = extract<39:32>(v19022)
  t777 = extract<31:24>(v19022)
  t778 = extract<23:16>(v19022)
  t779 = extract<15:8>(v19022)
  t780 = extract<31:0>(v19240)
  t781 = (0x1a43b259 & v19242)
  t782 = extract<31:0>(v19360)
  t783 = (v19368 & 0x121bf95)
  t784 = extract<31:0>(v11997)
  t785 = (0xe060c536 & v19949)
  t786 = (extract<31:0>(v20055) - 0x7030629b)
  t787 = (v20079 - v20048)
  t788 = (extract<31:0>(v20077) + zext<?>(v20118))
  t789 = (v19954 - v20039)
  t790 = (v20124 - (extract<31:0>(v20101) + zext<?>(v20135)))
  t791 = extract<63:56>(v20584)
  t792 = extract<55:48>(v20584)
  t793 = extract<47:40>(v20584)
  t794 = extract<39:32>(v20584)
  t795 = extract<31:24>(v20584)
  t796 = extract<23:16>(v20584)
  t797 = extract<15:8>(v20584)
  t798 = extract<63:56>(v19867)
  t799 = extract<55:48>(v19867)
  t800 = extract<47:40>(v19867)
  t801 = extract<39:32>(v19867)
  t802 = extract<31:24>(v19867)
  t803 = extract<23:16>(v19867)
  t804 = extract<15:8>(v19867)
  t805 = extract<63:56>(v19941)
  t806 = extract<55:48>(v19941)
  t807 = extract<47:40>(v19941)
  t808 = extract<39:32>(v19941)
  t809 = extract<31:24>(v19941)
  t810 = extract<23:16>(v19941)
  t811 = extract<15:8>(v19941)
  t812 = extract<63:56>(v20232)
  t813 = extract<55:48>(v20232)
  t814 = extract<47:40>(v20232)
  t815 = extract<39:32>(v20232)
  t816 = extract<31:24>(v20232)
  t817 = extract<23:16>(v20232)
  t818 = extract<15:8>(v20232)
  t819 = extract<63:56>(v20817)
  t820 = extract<55:48>(v20817)
  t821 = extract<47:40>(v20817)
  t822 = extract<39:32>(v20817)
  t823 = extract<31:24>(v20817)
  t824 = extract<23:16>(v20817)
  t825 = extract<15:8>(v20817)
  t826 = extract<63:56>(v20994)
  t827 = extract<55:48>(v20994)
  t828 = extract<47:40>(v20994)
  t829 = extract<39:32>(v20994)
  t830 = extract<31:24>(v20994)
  t831 = extract<23:16>(v20994)
  t832 = extract<15:8>(v20994)
  t833 = extract<63:56>(v21053)
  t834 = extract<55:48>(v21053)
  t835 = extract<47:40>(v21053)
  t836 = extract<39:32>(v21053)
  t837 = extract<31:24>(v21053)
  t838 = extract<23:16>(v21053)
  t839 = extract<15:8>(v21053)
  t840 = extract<63:56>(v21361)
  t841 = extract<55:48>(v21361)
  t842 = extract<47:40>(v21361)
  t843 = extract<39:32>(v21361)
  t844 = extract<31:24>(v21361)
  t845 = extract<23:16>(v21361)
  t846 = extract<15:8>(v21361)
  t847 = extract<63:56>(v21401)
  t848 = extract<55:48>(v21401)
  t849 = extract<47:40>(v21401)
  t850 = extract<39:32>(v21401)
  t851 = extract<31:24>(v21401)
  t852 = extract<23:16>(v21401)
  t853 = extract<15:8>(v21401)
  t854 = extract<63:56>(v21414)
  t855 = extract<55:48>(v21414)
  t856 = extract<47:40>(v21414)
  t857 = extract<39:32>(v21414)
  t858 = extract<31:24>(v21414)
  t859 = extract<23:16>(v21414)
  t860 = extract<15:8>(v21414)
  t861 = extract<63:56>(v21427)
  t862 = extract<55:48>(v21427)
  t863 = extract<47:40>(v21427)
  t864 = extract<39:32>(v21427)
  t865 = extract<31:24>(v21427)
  t866 = extract<23:16>(v21427)
  t867 = extract<15:8>(v21427)
  t868 = extract<63:56>(v21539)
  t869 = extract<55:48>(v21539)
  t870 = extract<47:40>(v21539)
  t871 = extract<39:32>(v21539)
  t872 = extract<31:24>(v21539)
  t873 = extract<23:16>(v21539)
  t874 = extract<15:8>(v21539)
  t875 = extract<63:56>(v21574)
  t876 = extract<55:48>(v21574)
  t877 = extract<47:40>(v21574)
  t878 = extract<39:32>(v21574)
  t879 = extract<31:24>(v21574)
  t880 = extract<23:16>(v21574)
  t881 = extract<15:8>(v21574)
  t882 = extract<63:56>(v21613)
  t883 = extract<55:48>(v21613)
  t884 = extract<47:40>(v21613)
  t885 = extract<39:32>(v21613)
  t886 = extract<31:24>(v21613)
  t887 = extract<23:16>(v21613)
  t888 = extract<15:8>(v21613)
  t889 = extract<63:56>(v21626)
  t890 = extract<55:48>(v21626)
  t891 = extract<47:40>(v21626)
  t892 = extract<39:32>(v21626)
  t893 = extract<31:24>(v21626)
  t894 = extract<23:16>(v21626)
  t895 = extract<15:8>(v21626)
  t896 = extract<63:56>(v23275)
  t897 = extract<55:48>(v23275)
  t898 = extract<47:40>(v23275)
  t899 = extract<39:32>(v23275)
  t900 = extract<31:24>(v23275)
  t901 = extract<23:16>(v23275)
  t902 = extract<15:8>(v23275)
  t903 = extract<63:56>(v23418)
  t904 = extract<55:48>(v23418)
  t905 = extract<47:40>(v23418)
  t906 = extract<39:32>(v23418)
  t907 = extract<31:24>(v23418)
  t908 = extract<23:16>(v23418)
  t909 = extract<15:8>(v23418)
  t910 = (v23513 - v23520)
  t911 = (extract<31:0>(v23532) & extract<31:0>(v23460))
  t912 = extract<63:56>(v23535)
  t913 = extract<55:48>(v23535)
  t914 = extract<47:40>(v23535)
  t915 = extract<39:32>(v23535)
  t916 = extract<31:24>(v23534)
  t917 = extract<23:16>(v23534)
  t918 = extract<15:8>(v23534)
  t919 = (extract<31:0>(v23981) & 0x1)
  t920 = extract<63:56>(v23984)
  t921 = extract<55:48>(v23984)
  t922 = extract<47:40>(v23984)
  t923 = extract<39:32>(v23984)
  t924 = extract<31:24>(v23983)
  t925 = extract<23:16>(v23983)
  t926 = extract<15:8>(v23983)
  t927 = extract<63:56>(v24055)
  t928 = extract<55:48>(v24055)
  t929 = extract<47:40>(v24055)
  t930 = extract<39:32>(v24055)
  t931 = extract<31:24>(v24055)
  t932 = extract<23:16>(v24055)
  t933 = extract<15:8>(v24055)
  t934 = extract<63:56>(v24185)
  t935 = extract<55:48>(v24185)
  t936 = extract<47:40>(v24185)
  t937 = extract<39:32>(v24185)
  t938 = extract<31:24>(v24185)
  t939 = extract<23:16>(v24185)
  t940 = extract<15:8>(v24185)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1428ff5a3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141a67245: mov rbp, rsp
    rbp = v2770;

    // 0x141a67256: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x141a6725e: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x141a67291: mov rbx, rax
    rbx = v2847;

    // 0x141a672a6: mov r11, rax
    r11 = v2874;

    // 0x141a672ad: mov r15, qword ptr [r12 + 0xf0]
    r15 = v2406;

    // 0x141a672de: mov r9, rsi
    r9 = v2938;

    // 0x141a672ff: mov rdi, r15
    rdi = v2889;

    // 0x141a67302: xor rdi, rsi
    rdi = v2963;

    // 0x141a67309: mov rcx, rdi
    rcx = v2974;

    // 0x141a67310: mov r8, rdi
    r8 = v2974;

    // 0x141a67335: mov rsi, r15
    rsi = v2889;

    // 0x141a67338: xor rsi, rdx
    rsi = v3033;

    // 0x141a6733f: mov rcx, rsi
    rcx = v3044;

    // 0x141a67346: mov rdi, rsi
    rdi = v3044;

    // 0x141a6735a: mov r10, r8
    r10 = v3029;

    // 0x141a67374: mov rdi, r15
    rdi = v2889;

    // 0x141a67377: xor rdi, rdx
    rdi = v3102;

    // 0x141a6737e: mov rcx, rdi
    rcx = v3113;

    // 0x141a67385: mov r8, rdi
    r8 = v3113;

    // 0x141a673ad: or r9, r11
    r9 = v2876;

    // 0x141a673b7: imul rbx, r9
    rbx = v2855;

    // 0x141a673d1: mov rdi, r15
    rdi = v2889;

    // 0x141a673d4: xor rdi, rsi
    rdi = v3229;

    // 0x141a673db: mov rcx, rdi
    rcx = v3240;

    // 0x141a673e2: mov r8, rdi
    r8 = v3240;

    // 0x141a6740d: mov r11, rcx
    r11 = v3301;

    // 0x141a67448: mov r9, rcx
    r9 = v3350;

    // 0x141a6744b: mov r14, rcx
    r14 = v3350;

    // 0x141a6744e: xor r9, r8
    r9 = v3352;

    // 0x141a67455: mov rcx, r9
    rcx = v3365;

    // 0x141a6745c: mov rdx, r9
    rdx = v3365;

    // 0x141a67473: mov r10, r14
    r10 = v3356;

    // 0x141a67476: xor r10, r9
    r10 = v3401;

    // 0x141a6747d: mov rcx, r10
    rcx = v3412;

    // 0x141a67484: mov rax, r10
    rax = v3412;

    // 0x141a674a6: mov r9, r14
    r9 = v3356;

    // 0x141a674a9: xor r9, r8
    r9 = v3463;

    // 0x141a674b0: mov rcx, r9
    rcx = v3474;

    // 0x141a674b7: mov r10, r9
    r10 = v3474;

    // 0x141a674f6: mov rdx, r11
    rdx = v3308;

    // 0x141a674fd: add rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x141a6750c: mov r12, qword ptr [r12 + 0x50]
    r12 = v2054;

    // 0x141a6751c: sub r12, rdx
    r12 = t1;

    // 0x141a6751f: imul r12, qword ptr [rbp - 0x48]
    r12 = v3592;

    // 0x141a67536: mov r9, r14
    r9 = v3356;

    // 0x141a67539: xor r9, r8
    r9 = v3620;

    // 0x141a67540: mov rcx, r9
    rcx = v3631;

    // 0x141a67547: mov r10, r9
    r10 = v3631;

    // 0x141a67583: mov r9, r14
    r9 = v3356;

    // 0x141a67586: xor r9, r8
    r9 = v3710;

    // 0x141a6758d: mov rcx, r9
    rcx = v3721;

    // 0x141a67594: mov rax, r9
    rax = v3721;

    // 0x141a675ab: mov r10, r14
    r10 = v3356;

    // 0x141a675ae: xor r10, r9
    r10 = v3757;

    // 0x141a675b5: mov rcx, r10
    rcx = v3768;

    // 0x141a675bc: mov r11, r10
    r11 = v3768;

    // 0x141a675d4: mov rbx, rax
    rbx = v3797;

    // 0x141a675fa: mov rax, r14
    rax = v3356;

    // 0x141a67604: mov r10, r14
    r10 = v3356;

    // 0x141a67607: xor r10, r9
    r10 = v3850;

    // 0x141a6760e: mov rcx, r10
    rcx = v3874;

    // 0x141a67615: mov r11, r10
    r11 = v3874;

    // 0x141a67629: mov r14, rbx
    r14 = v3819;

    // 0x141a67650: or rcx, r8
    rcx = v3830;

    // 0x141a67660: mov r9, rax
    r9 = v3852;

    // 0x141a67663: xor r9, r8
    r9 = v3979;

    // 0x141a6766a: mov rcx, r9
    rcx = v3990;

    // 0x141a67671: mov r10, r9
    r10 = v3990;

    // 0x141a676c5: or rcx, rdx
    rcx = v4071;

    // 0x141a676cc: imul rdi, rcx
    rdi = v3342;

    // 0x141a67701: mov r10, r15
    r10 = v2889;

    // 0x141a67704: xor r10, r9
    r10 = v4168;

    // 0x141a6770b: mov rcx, r10
    rcx = v4179;

    // 0x141a67712: mov rax, r10
    rax = v4179;

    // 0x141a67726: mov rbx, r15
    rbx = v2889;

    // 0x141a67729: xor rbx, r11
    rbx = v4208;

    // 0x141a67730: mov rcx, rbx
    rcx = v4219;

    // 0x141a67737: mov r14, rbx
    r14 = v4219;

    // 0x141a67769: mov r11, r15
    r11 = v2889;

    // 0x141a6776c: xor r11, r10
    r11 = v4286;

    // 0x141a67773: mov rcx, r11
    rcx = v4297;

    // 0x141a6777a: mov rbx, r11
    rbx = v4297;

    // 0x141a677a2: mov r14, qword ptr [rbp - 0x78]
    r14 = v2908;

    // 0x141a677a6: imul r8, r14
    r8 = v4131;

    // 0x141a677ac: or rcx, r9
    rcx = v4279;

    // 0x141a677bc: mov r10, r15
    r10 = v2889;

    // 0x141a677bf: xor r10, r9
    r10 = v4386;

    // 0x141a677c6: mov rcx, r10
    rcx = v4397;

    // 0x141a677cd: mov r11, r10
    r11 = v4397;

    // 0x141a677ee: mov rdx, qword ptr [rbp - 0x200]
    rdx = v2673;

    // 0x141a677f5: mov rcx, qword ptr [rdx]
    rcx = v2710;

    // 0x141a677ff: mov rcx, qword ptr [rdx + 8]
    rcx = v2048;

    // 0x141a6780a: mov rcx, qword ptr [rdx + 0x30]
    rcx = v2050;

    // 0x141a67815: mov rcx, qword ptr [rdx + 0xe8]
    rcx = v2051;

    // 0x141a67831: mov rcx, qword ptr [rdx + 0x150]
    rcx = v2403;

    // 0x141a6783f: mov rax, qword ptr [rdx + 0x158]
    rax = v2059;

    // 0x141a6784d: mov rcx, qword ptr [rdx + 0x170]
    rcx = v2049;

    // 0x141a6785b: mov rax, qword ptr [rbp - 0xb0]
    rax = v3003;

    // 0x141a67869: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3198;

    // 0x141a67883: imul rdi, rax
    rdi = v4160;

    // 0x141a67887: mov r9, rax
    r9 = v4599;

    // 0x141a6788a: mov r12, rdx
    r12 = v4582;

    // 0x141a678a7: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2874;

    // 0x141a678cd: mov rax, rsi
    rax = v4678;

    // 0x141a678f0: mov r10, qword ptr [rbp - 0x10]
    r10 = v4109;

    // 0x141a678f4: imul rdx, r10
    rdx = v4692;

    // 0x141a67908: mov rdx, rsi
    rdx = v4678;

    // 0x141a6790b: mov r8, rsi
    r8 = v4678;

    // 0x141a6791e: imul rsi, r9
    rsi = v4755;

    // 0x141a67928: mov r11, r14
    r11 = v4364;

    // 0x141a6792b: imul rax, r14
    rax = v4724;

    // 0x141a67946: mov r14, rdi
    r14 = v4650;

    // 0x141a67960: mov rax, r8
    rax = v4743;

    // 0x141a67983: imul rdx, r10
    rdx = v4855;

    // 0x141a67987: mov rax, r10
    rax = v4718;

    // 0x141a6799a: mov rdx, r8
    rdx = v4743;

    // 0x141a6799d: mov r10, r8
    r10 = v4743;

    // 0x141a679b0: imul rsi, r9
    rsi = v4918;

    // 0x141a679b4: mov r8, r9
    r8 = v4610;

    // 0x141a679bd: imul rdi, r11
    rdi = v4887;

    // 0x141a679e9: mov rdx, r10
    rdx = v4906;

    // 0x141a67a0c: imul rsi, rax
    rsi = v5013;

    // 0x141a67a20: mov rdx, r10
    rdx = v4906;

    // 0x141a67a33: imul rsi, r9
    rsi = v5072;

    // 0x141a67a3d: imul rdi, r11
    rdi = v5043;

    // 0x141a67a66: mov rdx, r10
    rdx = v4906;

    // 0x141a67a89: imul rsi, rax
    rsi = v5165;

    // 0x141a67a9d: mov rdx, r10
    rdx = v4906;

    // 0x141a67ab0: imul rsi, r9
    rsi = v5224;

    // 0x141a67aba: imul rdi, r11
    rdi = v5195;

    // 0x141a67ae3: mov rdx, r10
    rdx = v4906;

    // 0x141a67b06: imul rsi, rax
    rsi = v5317;

    // 0x141a67b1a: mov rdx, r10
    rdx = v4906;

    // 0x141a67b2d: imul rsi, r8
    rsi = v5376;

    // 0x141a67b3b: imul r9, r11
    r9 = v5347;

    // 0x141a67b5c: mov rsi, r10
    rsi = v4906;

    // 0x141a67b5f: mov rbx, r10
    rbx = v4906;

    // 0x141a67b62: mov r15, qword ptr [rbp - 0x280]
    r15 = v2803;

    // 0x141a67b6c: mov rdx, rsi
    rdx = v5452;

    // 0x141a67b6f: mov r10, rsi
    r10 = v5452;

    // 0x141a67b95: imul rsi, rax
    rsi = v5474;

    // 0x141a67b99: mov rdi, rax
    rdi = v4885;

    // 0x141a67ba3: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v2889;

    // 0x141a67baa: mov rcx, rdx
    rcx = v5533;

    // 0x141a67bb0: mov rax, rbx
    rax = v5448;

    // 0x141a67bb3: sub rax, rdx
    rax = v5545;

    // 0x141a67bb6: mov rbx, rdx
    rbx = v5533;

    // 0x141a67bb9: imul rax, r8
    rax = v5547;

    // 0x141a67bc0: mov r8, rax
    r8 = v5561;

    // 0x141a67c01: imul rsi, r14
    rsi = v5610;

    // 0x141a67c23: mov rdx, r10
    rdx = v5462;

    // 0x141a67c4d: imul rsi, rdi
    rsi = v5683;

    // 0x141a67c51: mov r13, rdi
    r13 = v5512;

    // 0x141a67c57: mov rcx, r12
    rcx = v4612;

    // 0x141a67c61: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4973;

    // 0x141a67c71: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5125;

    // 0x141a67c81: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5277;

    // 0x141a67ca2: mov r11, qword ptr [rbp - 0x78]
    r11 = v2908;

    // 0x141a67ca6: mov r12, qword ptr [rbp - 0x38]
    r12 = v5514;

    // 0x141a67caa: imul r12, r11
    r12 = v5874;

    // 0x141a67cae: mov rdi, r8
    rdi = v5569;

    // 0x141a67cbb: mov r8, rcx
    r8 = v5734;

    // 0x141a67cc9: imul rax, r11
    rax = v5726;

    // 0x141a67cde: mov rdi, rbx
    rdi = v5555;

    // 0x141a67cef: mov rsi, rbx
    rsi = v5555;

    // 0x141a67cf2: mov r12, rbx
    r12 = v5555;

    // 0x141a67cfe: mov rdi, rsi
    rdi = v5976;

    // 0x141a67d0c: or rdx, rcx
    rdx = v5965;

    // 0x141a67d1c: mov rbx, qword ptr [rbp - 0x60]
    rbx = v4930;

    // 0x141a67d20: imul rcx, rbx
    rcx = v6030;

    // 0x141a67d27: mov r8, rcx
    r8 = v6052;

    // 0x141a67d34: mov r9, qword ptr [rbp - 0xc0]
    r9 = v2805;

    // 0x141a67d3e: mov rdx, r10
    rdx = v5462;

    // 0x141a67d61: imul rsi, r13
    rsi = v6085;

    // 0x141a67d68: mov rcx, r8
    rcx = v6060;

    // 0x141a67d6e: mov r8, qword ptr [rbp - 0x48]
    r8 = v2874;

    // 0x141a67d7d: mov r13, r9
    r13 = v6064;

    // 0x141a67dab: mov r9, r8
    r9 = v6133;

    // 0x141a67dae: imul rdx, r11
    rdx = v6115;

    // 0x141a67db2: mov rsi, rdx
    rsi = v6214;

    // 0x141a67dd4: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5755;

    // 0x141a67ddf: or rdx, rcx
    rdx = v6233;

    // 0x141a67df3: imul rcx, rbx
    rcx = v6280;

    // 0x141a67dfa: mov r8, rcx
    r8 = v6302;

    // 0x141a67dff: mov rdi, qword ptr [rbp - 0x1b0]
    rdi = v4821;

    // 0x141a67e12: mov r10, rax
    r10 = v6262;

    // 0x141a67e3e: mov r14, r10
    r14 = v6336;

    // 0x141a67e7b: mov r10, rdi
    r10 = v6314;

    // 0x141a67e84: mov r8, rsi
    r8 = v6500;

    // 0x141a67e97: mov rdi, rsi
    rdi = v6522;

    // 0x141a67f31: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v4821;

    // 0x141a67f44: mov rax, qword ptr [rbp - 0x128]
    rax = v6336;

    // 0x141a67f99: mov rdi, qword ptr [rbp - 0x1f8]
    rdi = v6500;

    // 0x141a6802e: mov rdx, qword ptr [rbp - 0x190]
    rdx = v6355;

    // 0x141a680ce: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5789;

    // 0x141a680f9: mov r8, qword ptr [rbp - 0x48]
    r8 = v2874;

    // 0x141a68115: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v2805;

    // 0x141a6811f: mov rcx, qword ptr [rbp - 0x130]
    rcx = v5462;

    // 0x141a6814a: imul rdx, qword ptr [rbp - 0x10]
    rdx = v7526;

    // 0x141a68152: imul rcx, qword ptr [rbp - 0x78]
    rcx = v7556;

    // 0x141a68157: mov rdx, rcx
    rdx = v7564;

    // 0x141a68161: mov rax, qword ptr [rbp - 0xb8]
    rax = v2889;

    // 0x141a6817d: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5976;

    // 0x141a68188: or rcx, rax
    rcx = v7593;

    // 0x141a6819c: imul rdi, qword ptr [rbp - 0x60]
    rdi = v7634;

    // 0x141a681c5: mov rax, qword ptr [rbp - 0x298]
    rax = v4521;

    // 0x141a681cc: shr rax, 2
    rax = t2;

    // 0x141a681d0: mov ecx, eax
    rcx = t3;

    // 0x141a681d2: imul rcx, rsi
    rcx = t4;

    // 0x141a681dd: lea esi, [r9 + rcx]
    rsi = t5;

    // 0x141a681e1: mov ebx, esi
    rbx = t5;

    // 0x141a681e3: sub esi, eax
    rsi = t5;

    // 0x141a68200: mov eax, ecx
    rax = t6;

    // 0x141a68202: mov rdi, rcx
    rdi = v7706;

    // 0x141a68205: and eax, edx
    rax = t7;

    // 0x141a68207: and ebx, edx
    rbx = t8;

    // 0x141a6820e: mov edx, esi
    rdx = t5;

    // 0x141a68210: and edx, ecx
    rdx = t9;

    // 0x141a68217: add edx, edx
    rdx = t10;

    // 0x141a68219: neg edx
    rdx = t11;

    // 0x141a6821b: lea r14d, [rsi + rdx]
    r14 = t12;

    // 0x141a6821f: add r14d, 0x940
    r14 = t13;

    // 0x141a68226: lea r13d, [rsi + rcx]
    r13 = t14;

    // 0x141a6822a: mov r10d, esi
    r10 = t5;

    // 0x141a68232: and r10d, edx
    r10 = t15;

    // 0x141a68235: and r13d, edx
    r13 = t16;

    // 0x141a68238: and r14d, edx
    r14 = t17;

    // 0x141a6825d: mov rcx, rdi
    rcx = v7784;

    // 0x141a68267: mov r11d, ecx
    r11 = t18;

    // 0x141a6826a: shr r11d, 0xd
    r11 = t19;

    // 0x141a6826e: lea edi, [rsi + r11]
    rdi = t19;

    // 0x141a68272: and r11d, r15d
    r11 = t20;

    // 0x141a6827e: mov r9d, ecx
    r9 = t21;

    // 0x141a68281: shr r9d, 0xc
    r9 = t22;

    // 0x141a68292: add edi, r8d
    rdi = t19;

    // 0x141a68295: mov r12d, edi
    r12 = t19;

    // 0x141a68298: and r12d, r15d
    r12 = t23;

    // 0x141a6829b: sub edi, r9d
    rdi = t19;

    // 0x141a682a8: setb sil
    rsi = t24;

    // 0x141a682b5: sub edi, edx
    rdi = t19;

    // 0x141a682b7: mov r10d, edi
    r10 = t19;

    // 0x141a682ba: and r10d, r15d
    r10 = t25;

    // 0x141a682bd: lea ecx, [rdi + rsi]
    rcx = t26;

    // 0x141a682c4: add edi, edi
    rdi = t27;

    // 0x141a682c6: and edi, 0x97c
    rdi = t28;

    // 0x141a682d2: seta bl
    rbx = t29;

    // 0x141a682da: add eax, ecx
    rax = t30;

    // 0x141a682dc: mov ecx, eax
    rcx = t30;

    // 0x141a682de: sub eax, ebx
    rax = t31;

    // 0x141a682e0: sub eax, edi
    rax = t32;

    // 0x141a682e2: mov r13d, eax
    r13 = t32;

    // 0x141a682e5: shl eax, 0xd
    rax = t33;

    // 0x141a682e8: or eax, r14d
    rax = t34;

    // 0x141a682ee: and ecx, r15d
    rcx = t35;

    // 0x141a682f7: and r13d, r15d
    r13 = t36;

    // 0x141a682fa: mov rcx, qword ptr [rbp - 0x190]
    rcx = v7407;

    // 0x141a6830a: mov r15, qword ptr [rbp - 0x270]
    r15 = v7784;

    // 0x141a68311: mov r14d, r15d
    r14 = t37;

    // 0x141a68314: shr r14d, 0x1a
    r14 = t38;

    // 0x141a68321: mov eax, r15d
    rax = t39;

    // 0x141a68324: shr eax, 0x19
    rax = t40;

    // 0x141a68330: mov r11, qword ptr [rbp - 0x28]
    r11 = v7892;

    // 0x141a68368: add r14b, byte ptr [rbp - 0x58]
    r14 = t41;

    // 0x141a6836c: add r14b, r8b
    r14 = t41;

    // 0x141a6836f: sub r14b, dl
    r14 = t41;

    // 0x141a68372: mov edx, dword ptr [rbp - 0xc8]
    rdx = t35;

    // 0x141a6837f: setb al
    rax = t42;

    // 0x141a68389: sete cl
    rcx = t43;

    // 0x141a6838c: shr r10d, 0xc
    r10 = t44;

    // 0x141a68390: lea r8d, [r14 + r14]
    r8 = t45;

    // 0x141a68394: or r10b, r8b
    r10 = t46;

    // 0x141a68397: and sil, cl
    rsi = t47;

    // 0x141a6839a: or sil, al
    rsi = t48;

    // 0x141a6839d: and r10b, 0xd
    r10 = t49;

    // 0x141a683a5: seta al
    rax = t50;

    // 0x141a683a8: or edi, ebx
    rdi = t51;

    // 0x141a683aa: neg edi
    rdi = t52;

    // 0x141a683b2: sete cl
    rcx = t53;

    // 0x141a683b5: and bl, cl
    rbx = t54;

    // 0x141a683b7: or bl, al
    rbx = t55;

    // 0x141a683b9: add bl, r10b
    rbx = t56;

    // 0x141a683bc: add sil, r14b
    rsi = t57;

    // 0x141a683bf: sub sil, bl
    rsi = t58;

    // 0x141a683c2: add sil, 0x26
    rsi = t59;

    // 0x141a683c6: movzx eax, sil
    rax = t60;

    // 0x141a683ca: shl eax, 0x1a
    rax = t61;

    // 0x141a683d2: mov edx, dword ptr [rbp - 0x18]
    rdx = t34;

    // 0x141a683d5: and edx, ecx
    rdx = t62;

    // 0x141a683d7: or edx, eax
    rdx = t63;

    // 0x141a683dc: mov rax, qword ptr [rbp - 0xb8]
    rax = v2889;

    // 0x141a683fb: mov rax, qword ptr [rbp - 0x190]
    rax = v7407;

    // 0x141a6841c: mov rdx, rcx
    rdx = v8612;

    // 0x141a68463: mov rdi, rdx
    rdi = v8664;

    // 0x141a68482: mov r13, rdi
    r13 = v8755;

    // 0x141a6849d: mov rax, qword ptr [rbp - 0x28]
    rax = v7892;

    // 0x141a6851d: mov rcx, r13
    rcx = v8795;

    // 0x141a6852c: mov r8, rax
    r8 = v9036;

    // 0x141a6854b: mov rax, qword ptr [rbp - 0x58]
    rax = v8222;

    // 0x141a68571: mov rdx, qword ptr [rbp - 0x28]
    rdx = v7892;

    // 0x141a68606: mov eax, dword ptr [rbp - 0x18]
    rax = t63;

    // 0x141a68609: sub r10d, eax
    r10 = t64;

    // 0x141a6860c: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2874;

    // 0x141a68610: imul r10d, esi
    r10 = t64;

    // 0x141a68614: add r10d, eax
    r10 = t65;

    // 0x141a6862f: mov rcx, qword ptr [rbp - 0x130]
    rcx = v5462;

    // 0x141a6865a: imul rdx, qword ptr [rbp - 0x10]
    rdx = v9413;

    // 0x141a68662: imul rcx, qword ptr [rbp - 0x78]
    rcx = v9443;

    // 0x141a68667: mov r8, rcx
    r8 = v9451;

    // 0x141a68671: mov rax, qword ptr [rbp - 0xb8]
    rax = v2889;

    // 0x141a6868d: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5976;

    // 0x141a68698: mov rdi, qword ptr [rbp - 0x40]
    rdi = v5823;

    // 0x141a686a3: or rcx, rax
    rcx = v9480;

    // 0x141a686b7: imul rdi, qword ptr [rbp - 0x60]
    rdi = v9527;

    // 0x141a686c1: mov rcx, qword ptr [rbp - 0x1e0]
    rcx = v4656;

    // 0x141a686d0: mov r15, rcx
    r15 = v9559;

    // 0x141a6872a: mov rax, rdx
    rax = v9509;

    // 0x141a68739: mov r14, rdx
    r14 = v9717;

    // 0x141a68751: mov rdx, rcx
    rdx = v9755;

    // 0x141a68800: mov r13, qword ptr [rbp - 0x1f0]
    r13 = v9509;

    // 0x141a68815: mov rbx, qword ptr [rbp - 0x1e0]
    rbx = v4656;

    // 0x141a68852: mov r9, qword ptr [rbp - 0xc8]
    r9 = v9755;

    // 0x141a68881: mov rsi, qword ptr [rbp - 0x250]
    rsi = v10048;

    // 0x141a688d4: mov rax, qword ptr [rbp - 0x188]
    rax = v5838;

    // 0x141a688db: mov rcx, qword ptr [rbp - 0x1d8]
    rcx = v5857;

    // 0x141a688e9: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v5632;

    // 0x141a688f0: mov r8, qword ptr [rbp - 0x38]
    r8 = v5890;

    // 0x141a688f4: mov r9, qword ptr [rbp - 0x180]
    r9 = v5911;

    // 0x141a689b6: mov rdx, qword ptr [rbp - 0x90]
    rdx = v6154;

    // 0x141a689bd: mov r8, qword ptr [rbp - 0x110]
    r8 = v6197;

    // 0x141a689fc: mov r8, qword ptr [rbp - 0x48]
    r8 = v2874;

    // 0x141a68a1c: mov rcx, qword ptr [rbp - 0x130]
    rcx = v5462;

    // 0x141a68a33: imul rdx, qword ptr [rbp - 0x10]
    rdx = v10790;

    // 0x141a68a4f: imul rcx, qword ptr [rbp - 0x78]
    rcx = v10820;

    // 0x141a68a54: mov rdx, rcx
    rdx = v10828;

    // 0x141a68a5e: mov rax, qword ptr [rbp - 0xb8]
    rax = v2889;

    // 0x141a68a7a: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5976;

    // 0x141a68a85: or rcx, rax
    rcx = v10857;

    // 0x141a68a99: imul rsi, qword ptr [rbp - 0x60]
    rsi = v10898;

    // 0x141a68aa1: mov rdi, rsi
    rdi = v10920;

    // 0x141a68aa4: mov rax, qword ptr [rbp - 0xb0]
    rax = v3003;

    // 0x141a68ae9: mov r8, rsi
    r8 = v10941;

    // 0x141a68bbe: mov rdx, r13
    rdx = v10327;

    // 0x141a68bd4: mov r13, qword ptr [rbp - 0x1d8]
    r13 = v11017;

    // 0x141a68c0f: mov r9, qword ptr [rbp - 0x118]
    r9 = v5926;

    // 0x141a68c1e: mov r13, qword ptr [rbp - 0x98]
    r13 = v6135;

    // 0x141a68c30: mov rcx, qword ptr [rbp - 0x40]
    rcx = v11105;

    // 0x141a68ca5: mov rcx, qword ptr [rbp - 0x120]
    rcx = v6214;

    // 0x141a68cb6: mov rdx, qword ptr [rbp - 0x70]
    rdx = v6382;

    // 0x141a68cfb: mov rax, qword ptr [rbp - 0x290]
    rax = v3577;

    // 0x141a68d02: shr rax, 2
    rax = t66;

    // 0x141a68d06: mov eax, eax
    rax = t67;

    // 0x141a68d08: imul rax, rcx
    rax = t68;

    // 0x141a68d0c: mov rsi, qword ptr [rbp - 0x188]
    rsi = v10327;

    // 0x141a68d15: mov rcx, rax
    rcx = v11806;

    // 0x141a68d21: add eax, esi
    rax = t69;

    // 0x141a68d23: mov r10, rcx
    r10 = v11814;

    // 0x141a68d26: mov ecx, eax
    rcx = t69;

    // 0x141a68d2a: sub eax, edx
    rax = t69;

    // 0x141a68d2c: mov edx, r10d
    rdx = t70;

    // 0x141a68d34: and edx, esi
    rdx = t71;

    // 0x141a68d3c: and ecx, esi
    rcx = t72;

    // 0x141a68d44: mov edx, eax
    rdx = t69;

    // 0x141a68d46: and edx, r8d
    rdx = t73;

    // 0x141a68d49: add edx, edx
    rdx = t74;

    // 0x141a68d4b: neg edx
    rdx = t75;

    // 0x141a68d4d: lea esi, [rax + rdx]
    rsi = t76;

    // 0x141a68d50: add esi, 0x536
    rsi = t77;

    // 0x141a68d56: lea edi, [rax + r8]
    rdi = t78;

    // 0x141a68d5a: mov r9d, eax
    r9 = t69;

    // 0x141a68d62: and r9d, edx
    r9 = t79;

    // 0x141a68d65: and edi, edx
    rdi = t80;

    // 0x141a68d67: and esi, edx
    rsi = t81;

    // 0x141a68d69: mov r11d, r10d
    r11 = t82;

    // 0x141a68d6c: shr r11d, 0xd
    r11 = t83;

    // 0x141a68d70: mov eax, r11d
    rax = t83;

    // 0x141a68d73: and eax, edx
    rax = t84;

    // 0x141a68d81: mov eax, r10d
    rax = t85;

    // 0x141a68d84: mov r12, r10
    r12 = v11843;

    // 0x141a68d87: shr eax, 0xc
    rax = t86;

    // 0x141a68da6: seta dl
    rdx = t87;

    // 0x141a68da9: mov rax, qword ptr [rbp - 0x40]
    rax = v11105;

    // 0x141a68dad: add eax, r11d
    rax = t83;

    // 0x141a68db7: add eax, edx
    rax = t88;

    // 0x141a68db9: mov r10d, eax
    r10 = t88;

    // 0x141a68dbc: and r10d, r13d
    r10 = t89;

    // 0x141a68dc6: sub eax, ebx
    rax = t88;

    // 0x141a68dce: setb r10b
    r10 = t90;

    // 0x141a68dd9: mov rcx, qword ptr [rbp - 0x100]
    rcx = v7564;

    // 0x141a68de8: mov r9, qword ptr [rbp - 0x108]
    r9 = v7748;

    // 0x141a68def: mov r14d, dword ptr [rbp - 0x158]
    r14 = t65;

    // 0x141a68dfa: sub eax, r8d
    rax = t88;

    // 0x141a68dfd: mov ecx, eax
    rcx = t88;

    // 0x141a68dff: and ecx, r13d
    rcx = t91;

    // 0x141a68e08: lea r15d, [rax + r10]
    r15 = t92;

    // 0x141a68e0c: add eax, eax
    rax = t93;

    // 0x141a68e0e: and eax, 0x60c
    rax = t94;

    // 0x141a68e19: seta r9b
    r9 = t95;

    // 0x141a68e22: add ecx, r15d
    rcx = t96;

    // 0x141a68e25: mov r14d, ecx
    r14 = t96;

    // 0x141a68e28: sub ecx, r9d
    rcx = t97;

    // 0x141a68e2b: sub ecx, eax
    rcx = t98;

    // 0x141a68e2d: mov ebx, ecx
    rbx = t98;

    // 0x141a68e2f: shl ecx, 0xd
    rcx = t99;

    // 0x141a68e32: or ecx, esi
    rcx = t100;

    // 0x141a68e34: mov rsi, r12
    rsi = v11997;

    // 0x141a68e3e: mov edi, esi
    rdi = t101;

    // 0x141a68e40: shr edi, 0x1a
    rdi = t102;

    // 0x141a68e43: mov r12, rdi
    r12 = v12281;

    // 0x141a68e4d: mov edi, esi
    rdi = t103;

    // 0x141a68e4f: shr edi, 0x19
    rdi = t104;

    // 0x141a68e61: mov rdi, qword ptr [rbp - 0x178]
    rdi = v11397;

    // 0x141a68e68: add edi, r12d
    rdi = t102;

    // 0x141a68e6b: sub dil, sil
    rdi = t105;

    // 0x141a68e6e: and r14d, r13d
    r14 = t106;

    // 0x141a68e71: and ebx, r13d
    rbx = t107;

    // 0x141a68e7a: mov r12d, dword ptr [rbp - 0x98]
    r12 = t89;

    // 0x141a68e89: seta sil
    rsi = t108;

    // 0x141a68e8d: lea r13d, [rdx + r11]
    r13 = t109;

    // 0x141a68e98: sete r13b
    r13 = t110;

    // 0x141a68e9c: and dl, r13b
    rdx = t111;

    // 0x141a68e9f: or dl, sil
    rdx = t112;

    // 0x141a68ea2: add dl, dil
    rdx = t113;

    // 0x141a68eac: sete sil
    rsi = t114;

    // 0x141a68eb0: and r10b, sil
    r10 = t115;

    // 0x141a68ebb: setb sil
    rsi = t116;

    // 0x141a68ebf: or sil, r10b
    rsi = t117;

    // 0x141a68eca: seta dil
    rdi = t118;

    // 0x141a68ee5: sub dl, r8b
    rdx = t113;

    // 0x141a68ee8: lea edi, [rdx + rdx]
    rdi = t119;

    // 0x141a68eeb: and dil, 0x30
    rdi = t120;

    // 0x141a68eef: mov ebx, r9d
    rbx = t121;

    // 0x141a68ef2: or bx, ax
    rbx = t122;

    // 0x141a68ef5: sete al
    rax = t123;

    // 0x141a68ef8: and r9b, al
    r9 = t124;

    // 0x141a68f07: mov rax, qword ptr [rbp - 0x160]
    rax = v9451;

    // 0x141a68f12: seta bl
    rbx = t125;

    // 0x141a68f15: mov r10, qword ptr [rbp - 0x168]
    r10 = v9598;

    // 0x141a68f24: or bl, r9b
    rbx = t126;

    // 0x141a68f27: or bl, dil
    rbx = t127;

    // 0x141a68f2a: add dl, sil
    rdx = t128;

    // 0x141a68f2d: sub dl, bl
    rdx = t129;

    // 0x141a68f2f: add dl, 0x38
    rdx = t130;

    // 0x141a68f32: movzx eax, dl
    rax = t131;

    // 0x141a68f35: shl eax, 0x1a
    rax = t132;

    // 0x141a68f3d: and ecx, edx
    rcx = t133;

    // 0x141a68f3f: or ecx, eax
    rcx = t134;

    // 0x141a68f44: sub ecx, eax
    rcx = t135;

    // 0x141a68f46: imul ecx, dword ptr [rbp - 0x48]
    rcx = t135;

    // 0x141a68f4a: add ecx, eax
    rcx = t136;

    // 0x141a68f4c: mov rax, qword ptr [rbp - 0x90]
    rax = v10828;

    // 0x141a68f56: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v10982;

    // 0x141a68f60: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4534;

    // 0x141a68f67: mov rax, rdx
    rax = v12676;

    // 0x141a68f6a: shr rax, 0x21
    rax = t137;

    // 0x141a68f6e: lea rcx, [rdx + 0x50]
    rcx = t138;

    // 0x141a68f7c: and rcx, rbx
    rcx = t139;

    // 0x141a68f83: adc eax, 0
    rax = t140;

    // 0x141a68f86: shl rax, 0x21
    rax = t141;

    // 0x141a68f91: sub rcx, r13
    rcx = t142;

    // 0x141a68f94: add rcx, rax
    rcx = t143;

    // 0x141a68f97: mov r15, qword ptr [rbp - 0x198]
    r15 = v4071;

    // 0x141a68f9e: imul rcx, r15
    rcx = v12732;

    // 0x141a68fa2: mov r9, r8
    r9 = v12546;

    // 0x141a68fa8: mov rax, r9
    rax = v12748;

    // 0x141a68fab: sub rax, rcx
    rax = t144;

    // 0x141a68fae: add rcx, r13
    rcx = t145;

    // 0x141a68fb1: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3180;

    // 0x141a68fb8: imul rax, rsi
    rax = v12758;

    // 0x141a68fc0: mov rcx, rdx
    rcx = v12676;

    // 0x141a68fc3: sub rcx, r13
    rcx = t146;

    // 0x141a68fc6: imul rcx, r15
    rcx = v12784;

    // 0x141a68fca: sub r9, rcx
    r9 = t147;

    // 0x141a68fcd: mov r10, rcx
    r10 = v12792;

    // 0x141a68fd0: imul r9, rsi
    r9 = v12796;

    // 0x141a68fe5: mov r14, qword ptr [rbp - 0xc0]
    r14 = v2805;

    // 0x141a68fef: mov r11, qword ptr [rbp - 0x130]
    r11 = v5462;

    // 0x141a68ff6: mov rdx, r11
    rdx = v12832;

    // 0x141a69021: sub rdx, rsi
    rdx = v12867;

    // 0x141a69031: mov r9, qword ptr [rbp - 0x138]
    r9 = v5482;

    // 0x141a6903b: add rcx, rsi
    rcx = v12895;

    // 0x141a6904b: imul rdi, r15
    rdi = v12885;

    // 0x141a69052: add r10, r13
    r10 = t148;

    // 0x141a6905c: imul rsi, qword ptr [rbp - 0x78]
    rsi = v12925;

    // 0x141a69068: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v2889;

    // 0x141a69073: mov r10, rbx
    r10 = v12689;

    // 0x141a6907d: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5976;

    // 0x141a69088: or rdx, rcx
    rdx = v12979;

    // 0x141a69091: mov rdi, qword ptr [rbp - 0x60]
    rdi = v4930;

    // 0x141a69095: imul r13, rdi
    r13 = v13018;

    // 0x141a690c9: add rbx, rdx
    rbx = v13066;

    // 0x141a690d6: mov r8, qword ptr [rbp - 0x48]
    r8 = v2874;

    // 0x141a690da: imul r13, r8
    r13 = v13095;

    // 0x141a690f7: lea rcx, [rdx + rbx]
    rcx = v13129;

    // 0x141a69127: mov rcx, rbx
    rcx = v13186;

    // 0x141a6913a: imul rdx, r15
    rdx = v13216;

    // 0x141a6916e: imul rsi, r8
    rsi = v13255;

    // 0x141a69189: mov rcx, r11
    rcx = v12832;

    // 0x141a691ac: imul rdx, rdi
    rdx = v13325;

    // 0x141a691ba: mov rcx, qword ptr [rbp - 0x1f0]
    rcx = v9509;

    // 0x141a691cb: mov rdi, rcx
    rdi = v13374;

    // 0x141a691ce: mov rdx, qword ptr [rbp - 0x1b0]
    rdx = v4821;

    // 0x141a691d9: mov rsi, qword ptr [rbp - 0x190]
    rsi = v7407;

    // 0x141a691ee: mov r14, qword ptr [rbp - 0x1e0]
    r14 = v4656;

    // 0x141a691f5: mov r8, qword ptr [rbp - 0x188]
    r8 = v10327;

    // 0x141a69230: mov r15, r8
    r15 = v13455;

    // 0x141a69265: mov rcx, qword ptr [rbp - 0x258]
    rcx = v8795;

    // 0x141a69277: mov rsi, qword ptr [rbp - 0x180]
    rsi = v11997;

    // 0x141a6927e: lea ecx, [rax + rsi]
    rcx = t149;

    // 0x141a69281: sub ecx, edx
    rcx = t149;

    // 0x141a6928f: mov edx, ecx
    rdx = t149;

    // 0x141a69291: sub edx, eax
    rdx = t149;

    // 0x141a69293: mov r9d, edx
    r9 = t149;

    // 0x141a69296: and edx, 0x729
    rdx = t150;

    // 0x141a6929c: add edx, edx
    rdx = t151;

    // 0x141a692a0: lea esi, [rcx + rax]
    rsi = t149;

    // 0x141a692a3: add esi, 0x1729
    rsi = t152;

    // 0x141a692a9: mov r14d, esi
    r14 = t152;

    // 0x141a692ac: sub esi, edx
    rsi = t153;

    // 0x141a692ba: mov rax, qword ptr [rbp - 0x120]
    rax = v13355;

    // 0x141a692c1: imul rax, qword ptr [rbp - 0x48]
    rax = v13819;

    // 0x141a692d4: mov r8, qword ptr [rbp - 0x30]
    r8 = v13467;

    // 0x141a692e2: mov r11, qword ptr [rbp - 0xa8]
    r11 = v13507;

    // 0x141a692f8: mov r11, qword ptr [rbp - 0xa0]
    r11 = v13580;

    // 0x141a6932e: and ecx, eax
    rcx = t154;

    // 0x141a6934a: and r9d, eax
    r9 = t155;

    // 0x141a69354: and r14d, eax
    r14 = t156;

    // 0x141a6935e: and esi, eax
    rsi = t157;

    // 0x141a69366: mov rsi, qword ptr [rbp - 0x1e8]
    rsi = v9717;

    // 0x141a69373: mov rax, qword ptr [rbp - 0x268]
    rax = v6522;

    // 0x141a6937a: mov r13, qword ptr [rbp - 0x28]
    r13 = v7892;

    // 0x141a6938c: mov r15, rsi
    r15 = v14079;

    // 0x141a693a7: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v9755;

    // 0x141a693ae: mov rsi, qword ptr [rbp - 0x40]
    rsi = v11105;

    // 0x141a693e1: mov r12, qword ptr [rbp - 0xa8]
    r12 = v13870;

    // 0x141a69423: mov r10, rsi
    r10 = v14353;

    // 0x141a69428: mov r8, qword ptr [rbp - 0xa0]
    r8 = v13899;

    // 0x141a69443: mov r11, r8
    r11 = v14364;

    // 0x141a6944e: mov rsi, qword ptr [rbp - 0x158]
    rsi = v12806;

    // 0x141a69455: mov r15, qword ptr [rbp - 0x88]
    r15 = v12933;

    // 0x141a6946e: mov rbx, qword ptr [rbp - 0x10]
    rbx = v14223;

    // 0x141a69493: mov r12, rdi
    r12 = v14488;

    // 0x141a694b7: mov rsi, qword ptr [rbp - 0x100]
    rsi = v13933;

    // 0x141a694f2: mov r13, rbx
    r13 = v14445;

    // 0x141a69500: mov r10, rdx
    r10 = v14315;

    // 0x141a6950f: mov rcx, qword ptr [rbp - 0x38]
    rcx = v14400;

    // 0x141a6956c: mov rsi, qword ptr [rbp - 0x2b8]
    rsi = v13963;

    // 0x141a6957e: mov rax, qword ptr [rbp - 0x40]
    rax = v11105;

    // 0x141a69588: mov rdx, qword ptr [rbp - 0x100]
    rdx = v13933;

    // 0x141a695a4: mov r8, qword ptr [rbp - 0xf0]
    r8 = v14355;

    // 0x141a695bb: mov r9, rcx
    r9 = v14676;

    // 0x141a695c3: mov r15, qword ptr [rbp - 0x88]
    r15 = v14587;

    // 0x141a695db: mov r11, r10
    r11 = v14948;

    // 0x141a69604: mov ecx, dword ptr [rbp - 0x168]
    rcx = t154;

    // 0x141a69611: seta al
    rax = t158;

    // 0x141a69635: mov rbx, rsi
    rbx = v15065;

    // 0x141a69638: mov rdx, qword ptr [rbp - 0x110]
    rdx = v14187;

    // 0x141a69643: mov r12, r13
    r12 = v14625;

    // 0x141a6965e: mov r10, qword ptr [rbp - 0xe8]
    r10 = v14495;

    // 0x141a69673: mov r9, qword ptr [rbp - 0xe0]
    r9 = v14701;

    // 0x141a6967f: mov r13, qword ptr [rbp - 0x70]
    r13 = v14807;

    // 0x141a696ba: mov r11, qword ptr [rbp - 0x2c0]
    r11 = v11968;

    // 0x141a696c1: add r11d, dword ptr [rbp - 0x1a0]
    r11 = t83;

    // 0x141a696c8: add r11d, edx
    r11 = t83;

    // 0x141a696cb: add r11d, r12d
    r11 = t83;

    // 0x141a696d5: sub r11d, r8d
    r11 = t83;

    // 0x141a696d8: add r11d, r14d
    r11 = t83;

    // 0x141a696db: sub r11d, dword ptr [rbp - 0xf0]
    r11 = t83;

    // 0x141a696e2: sub r11d, dword ptr [rbp - 0x90]
    r11 = t83;

    // 0x141a696ef: add r11d, edi
    r11 = t83;

    // 0x141a696f2: mov r15, qword ptr [rbp - 0x38]
    r15 = v14400;

    // 0x141a696f6: sub r11d, r15d
    r11 = t83;

    // 0x141a696f9: sub r11d, r10d
    r11 = t83;

    // 0x141a696fc: add r11d, esi
    r11 = t83;

    // 0x141a69702: mov rsi, qword ptr [rbp - 0x88]
    rsi = v14587;

    // 0x141a69709: sub r11d, esi
    r11 = t83;

    // 0x141a6970c: sub r11d, r9d
    r11 = t83;

    // 0x141a69715: add r11d, eax
    r11 = t83;

    // 0x141a69718: sub r11d, r13d
    r11 = t83;

    // 0x141a6971b: mov r9, qword ptr [rbp - 0x2b0]
    r9 = v14948;

    // 0x141a69722: sub r11d, r9d
    r11 = t83;

    // 0x141a69725: add r11d, dword ptr [rbp - 0xa8]
    r11 = t159;

    // 0x141a69733: sub r11d, r10d
    r11 = t159;

    // 0x141a69736: sub r11d, ebx
    r11 = t159;

    // 0x141a69739: mov ebx, r11d
    rbx = t159;

    // 0x141a69742: and ebx, r12d
    rbx = t160;

    // 0x141a6974d: mov r12, qword ptr [rbp - 0x160]
    r12 = v14029;

    // 0x141a6979e: mov rax, qword ptr [rbp - 0x170]
    rax = v14010;

    // 0x141a697f4: sub r11d, edi
    r11 = t159;

    // 0x141a697f7: mov eax, r11d
    rax = t159;

    // 0x141a697fa: and eax, esi
    rax = t161;

    // 0x141a69808: mov rsi, qword ptr [rbp - 0x160]
    rsi = v14029;

    // 0x141a6980f: mov edi, dword ptr [rbp - 0x21c]
    rdi = t156;

    // 0x141a69818: mov r8d, r11d
    r8 = t159;

    // 0x141a6981b: adc r8w, 0
    r8 = t162;

    // 0x141a69822: mov ebx, dword ptr [rbp - 0x220]
    rbx = t157;

    // 0x141a6982b: seta al
    rax = t163;

    // 0x141a69834: shr esi, 0xc
    rsi = t164;

    // 0x141a69837: lea edi, [rsi + r11*2]
    rdi = t165;

    // 0x141a6983b: and edi, 0x1ad7
    rdi = t166;

    // 0x141a69847: add r8d, 0x1d6b
    r8 = t167;

    // 0x141a6984e: mov esi, r8d
    rsi = t167;

    // 0x141a69851: sub r8d, eax
    r8 = t168;

    // 0x141a69854: sub r8d, edi
    r8 = t169;

    // 0x141a69857: mov edi, r8d
    rdi = t169;

    // 0x141a6985a: shl r8d, 0xd
    r8 = t170;

    // 0x141a6985e: or r8d, ebx
    r8 = t171;

    // 0x141a69868: mov r13, qword ptr [rbp - 0x58]
    r13 = v8222;

    // 0x141a6986c: mov r10, qword ptr [rbp - 0x250]
    r10 = v10048;

    // 0x141a6988e: and esi, r15d
    rsi = t172;

    // 0x141a69897: and edi, r15d
    rdi = t173;

    // 0x141a698a0: mov r8, qword ptr [rbp - 0x1e8]
    r8 = v14079;

    // 0x141a698a7: mov rdx, qword ptr [rbp - 0x30]
    rdx = v14146;

    // 0x141a698b1: mov rsi, qword ptr [rbp - 0x1a8]
    rsi = v10070;

    // 0x141a698cd: mov r14, r8
    r14 = v15922;

    // 0x141a698d0: seta bl
    rbx = t174;

    // 0x141a698d3: mov rdi, qword ptr [rbp - 0x1f8]
    rdi = v6500;

    // 0x141a698fe: seta bl
    rbx = t174;

    // 0x141a69901: mov r9, qword ptr [rbp - 0x10]
    r9 = v14223;

    // 0x141a69905: mov rsi, qword ptr [rbp - 0x2d0]
    rsi = v14294;

    // 0x141a6992b: seta bl
    rbx = t174;

    // 0x141a6994d: mov rdi, qword ptr [rbp - 0x268]
    rdi = v6522;

    // 0x141a6995f: sete bl
    rbx = t175;

    // 0x141a69973: seta bl
    rbx = t174;

    // 0x141a69976: or bl, sil
    rbx = t174;

    // 0x141a69986: sete bl
    rbx = t175;

    // 0x141a69989: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v14355;

    // 0x141a69997: seta bl
    rbx = t174;

    // 0x141a6999a: or bl, sil
    rbx = t174;

    // 0x141a699a6: mov r11, qword ptr [rbp - 0x310]
    r11 = v6784;

    // 0x141a699cd: mov rsi, qword ptr [rbp - 0x40]
    rsi = v11105;

    // 0x141a69a1b: mov r13, qword ptr [rbp - 0x58]
    r13 = v8222;

    // 0x141a69a29: mov rdx, r10
    rdx = v15851;

    // 0x141a69a32: mov rdi, qword ptr [rbp - 0x30]
    rdi = v15996;

    // 0x141a69a39: mov r12, qword ptr [rbp - 0x10]
    r12 = v16054;

    // 0x141a69a62: mov r11, qword ptr [rbp - 0x38]
    r11 = v14400;

    // 0x141a69a70: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v9755;

    // 0x141a69ab8: mov r15, qword ptr [rbp - 0x318]
    r15 = v6806;

    // 0x141a69b0e: mov rdx, qword ptr [rbp - 0x88]
    rdx = v14587;

    // 0x141a69b7e: mov r8, qword ptr [rbp - 0x10]
    r8 = v16054;

    // 0x141a69ba1: mov r9, qword ptr [rbp - 0x38]
    r9 = v16489;

    // 0x141a69bbd: mov r12, qword ptr [rbp - 0x70]
    r12 = v14807;

    // 0x141a69bcc: mov eax, dword ptr [rbp - 0x100]
    rax = t160;

    // 0x141a69bd9: seta al
    rax = t176;

    // 0x141a69bdc: mov esi, dword ptr [rbp - 0xa8]
    rsi = t177;

    // 0x141a69be2: mov rcx, qword ptr [rbp - 0x110]
    rcx = v15602;

    // 0x141a69be9: add ecx, esi
    rcx = t177;

    // 0x141a69bf1: sete cl
    rcx = t178;

    // 0x141a69bf4: and sil, cl
    rsi = t179;

    // 0x141a69bf7: or sil, al
    rsi = t180;

    // 0x141a69c0d: mov rax, qword ptr [rbp - 0x2e0]
    rax = v12952;

    // 0x141a69c20: mov rdx, qword ptr [rbp - 0x2e8]
    rdx = v13105;

    // 0x141a69c27: mov rdi, qword ptr [rbp - 0x2d8]
    rdi = v13285;

    // 0x141a69c46: mov r10, qword ptr [rbp - 0x1a8]
    r10 = v15939;

    // 0x141a69c4d: mov rbx, qword ptr [rbp - 0x30]
    rbx = v15996;

    // 0x141a69c55: mov rcx, r8
    rcx = v16842;

    // 0x141a69c87: mov r14, qword ptr [rbp - 0x88]
    r14 = v16724;

    // 0x141a69cb2: mov r12, qword ptr [rbp - 0x2c8]
    r12 = v12281;

    // 0x141a69cb9: add r12b, byte ptr [rbp - 0x260]
    r12 = t181;

    // 0x141a69cc0: add r12b, r10b
    r12 = t181;

    // 0x141a69cc3: add r12b, bl
    r12 = t181;

    // 0x141a69cc6: add r12b, cl
    r12 = t181;

    // 0x141a69cc9: sub r12b, dil
    r12 = t181;

    // 0x141a69ccf: add r12b, bl
    r12 = t181;

    // 0x141a69cd5: sub r12b, dl
    r12 = t181;

    // 0x141a69cd8: sub r12b, r11b
    r12 = t181;

    // 0x141a69cdb: add r12b, r15b
    r12 = t181;

    // 0x141a69cde: mov r11, qword ptr [rbp - 0x38]
    r11 = v16489;

    // 0x141a69ce2: sub r12b, r11b
    r12 = t181;

    // 0x141a69ce5: sub r12b, r9b
    r12 = t181;

    // 0x141a69ce8: add r12b, r8b
    r12 = t181;

    // 0x141a69ceb: sub r12b, r14b
    r12 = t181;

    // 0x141a69cee: sub r12b, sil
    r12 = t181;

    // 0x141a69cf7: add r12b, sil
    r12 = t181;

    // 0x141a69cfa: mov rcx, qword ptr [rbp - 0x70]
    rcx = v16970;

    // 0x141a69cfe: sub r12b, cl
    r12 = t181;

    // 0x141a69d01: sub r12b, r13b
    r12 = t181;

    // 0x141a69d04: add r12b, byte ptr [rbp - 0xa8]
    r12 = t182;

    // 0x141a69d19: sub r12b, dil
    r12 = t182;

    // 0x141a69d1c: sub r12b, al
    r12 = t182;

    // 0x141a69d1f: mov r13d, dword ptr [rbp - 0x150]
    r13 = t161;

    // 0x141a69dab: mov esi, dword ptr [rbp - 0x170]
    rsi = t183;

    // 0x141a69db1: mov eax, dword ptr [rbp - 0x160]
    rax = t166;

    // 0x141a69db7: add eax, esi
    rax = t184;

    // 0x141a69db9: neg eax
    rax = t185;

    // 0x141a69dc0: sete al
    rax = t186;

    // 0x141a69dc3: and sil, al
    rsi = t187;

    // 0x141a69dc6: mov edi, dword ptr [rbp - 0x178]
    rdi = t172;

    // 0x141a69dd3: seta al
    rax = t188;

    // 0x141a69dd6: or al, sil
    rax = t189;

    // 0x141a69dd9: sub r12b, cl
    r12 = t182;

    // 0x141a69ddc: sub r12b, dl
    r12 = t182;

    // 0x141a69ddf: mov esi, r13d
    rsi = t161;

    // 0x141a69de2: mov ecx, r13d
    rcx = t161;

    // 0x141a69de5: shr ecx, 0xc
    rcx = t190;

    // 0x141a69de8: lea edx, [r12 + r12]
    rdx = t191;

    // 0x141a69dec: or cl, dl
    rcx = t192;

    // 0x141a69dee: and cl, 0x1b
    rcx = t193;

    // 0x141a69df1: add cl, al
    rcx = t194;

    // 0x141a69df6: adc r12b, 0
    r12 = t195;

    // 0x141a69dfa: sub r12b, cl
    r12 = t196;

    // 0x141a69e02: mov edx, dword ptr [rbp - 0x144]
    rdx = t171;

    // 0x141a69e08: and edx, eax
    rdx = t197;

    // 0x141a69e0a: add r12b, 0xd
    r12 = t198;

    // 0x141a69e0e: movzx eax, r12b
    rax = t199;

    // 0x141a69e12: shl eax, 0x1a
    rax = t200;

    // 0x141a69e15: or edx, eax
    rdx = t201;

    // 0x141a69e17: mov rax, qword ptr [rbp - 0x120]
    rax = v13821;

    // 0x141a69e2f: mov r13, qword ptr [rbp - 0xc0]
    r13 = v2805;

    // 0x141a69e39: mov rdx, qword ptr [rbp - 0x130]
    rdx = v5462;

    // 0x141a69e64: imul rax, qword ptr [rbp - 0x60]
    rax = v17872;

    // 0x141a69e73: mov r10, qword ptr [rbp - 0xb8]
    r10 = v2889;

    // 0x141a69e7a: mov rsi, r10
    rsi = v17904;

    // 0x141a69e7d: xor rsi, rdx
    rsi = v17902;

    // 0x141a69e84: mov rcx, rsi
    rcx = v17915;

    // 0x141a69e8b: mov rdi, rsi
    rdi = v17915;

    // 0x141a69eb4: mov r9, qword ptr [rbp - 0x330]
    r9 = v3356;

    // 0x141a69ebb: mov rdx, r9
    rdx = v17983;

    // 0x141a69ebe: xor rdx, rax
    rdx = v17981;

    // 0x141a69ec5: mov rcx, rdx
    rcx = v17994;

    // 0x141a69ecc: mov rsi, rdx
    rsi = v17994;

    // 0x141a69ee4: mov r8, rsi
    r8 = v18034;

    // 0x141a69f06: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2908;

    // 0x141a69f1d: sub rdx, rax
    rdx = v18090;

    // 0x141a69f20: imul rdx, rcx
    rdx = v18092;

    // 0x141a69f24: add rdx, rax
    rdx = v18100;

    // 0x141a69f27: mov rcx, r8
    rcx = v18041;

    // 0x141a69f3a: mov r8, qword ptr [rbp - 0x1b8]
    r8 = v3692;

    // 0x141a69f4b: mov r11, rsi
    r11 = v18070;

    // 0x141a69f58: xor r9, rdi
    r9 = v18154;

    // 0x141a69f5f: mov rcx, r9
    rcx = v18163;

    // 0x141a69f66: mov rsi, r9
    rsi = v18163;

    // 0x141a69f70: mov rbx, qword ptr [rbp - 0x198]
    rbx = v4071;

    // 0x141a69f93: add rax, rdx
    rax = v18104;

    // 0x141a69fa3: mov r8, r10
    r8 = v17904;

    // 0x141a69fa6: xor r8, rdi
    r8 = v18250;

    // 0x141a69fad: mov rcx, r8
    rcx = v18261;

    // 0x141a69fb4: mov r10, r8
    r10 = v18261;

    // 0x141a69fcb: imul rdx, rbx
    rdx = v18292;

    // 0x141a69ff4: mov r15, qword ptr [rbp - 0x48]
    r15 = v2874;

    // 0x141a6a002: imul r9, rcx
    r9 = v18314;

    // 0x141a6a006: mov rcx, r10
    rcx = v18333;

    // 0x141a6a01f: mov r11, qword ptr [rbp - 0x1f0]
    r11 = v9509;

    // 0x141a6a026: mov rsi, r11
    rsi = v18415;

    // 0x141a6a033: xor rsi, rdi
    rsi = v18419;

    // 0x141a6a03a: mov rcx, rsi
    rcx = v18428;

    // 0x141a6a041: mov r14, rsi
    r14 = v18428;

    // 0x141a6a04e: mov r8, r11
    r8 = v18415;

    // 0x141a6a05b: xor r8, r10
    r8 = v18466;

    // 0x141a6a062: mov rcx, r8
    rcx = v18475;

    // 0x141a6a069: mov rsi, r8
    rsi = v18475;

    // 0x141a6a081: mov rdi, r11
    rdi = v18415;

    // 0x141a6a08e: xor rdi, r8
    rdi = v18528;

    // 0x141a6a095: mov rcx, rdi
    rcx = v18537;

    // 0x141a6a09c: mov r10, rdi
    r10 = v18537;

    // 0x141a6a0ca: mov r8, r15
    r8 = v18353;

    // 0x141a6a0cd: imul r12, r15
    r12 = v17944;

    // 0x141a6a0e7: mov rdi, qword ptr [rbp - 0x60]
    rdi = v4930;

    // 0x141a6a0f2: mov r12, rdi
    r12 = v18645;

    // 0x141a6a103: mov rdi, r11
    rdi = v18415;

    // 0x141a6a110: xor rdi, r8
    rdi = v18687;

    // 0x141a6a117: mov rcx, rdi
    rcx = v18696;

    // 0x141a6a11e: mov r10, rdi
    r10 = v18696;

    // 0x141a6a145: mov r15, rdi
    r15 = v18760;

    // 0x141a6a148: mov rdi, r11
    rdi = v18415;

    // 0x141a6a155: xor rdi, r8
    rdi = v18766;

    // 0x141a6a15c: mov rcx, rdi
    rcx = v18775;

    // 0x141a6a163: mov r10, rdi
    r10 = v18775;

    // 0x141a6a187: sub r10, rbx
    r10 = v18847;

    // 0x141a6a1a4: add rax, rbx
    rax = v18889;

    // 0x141a6a1bc: add rdx, rcx
    rdx = v18907;

    // 0x141a6a1c3: mov rax, qword ptr [rbp - 0x208]
    rax = v3950;

    // 0x141a6a1ca: or rax, qword ptr [rbp - 0x288]
    rax = v2938;

    // 0x141a6a1d1: or rax, qword ptr [rbp - 0x368]
    rax = v3837;

    // 0x141a6a1d8: or rax, qword ptr [rbp - 0x360]
    rax = v4054;

    // 0x141a6a1df: mov rcx, qword ptr [rbp - 0x350]
    rcx = v4469;

    // 0x141a6a1e6: mov rdx, qword ptr [rbp - 0x2f0]
    rdx = v14417;

    // 0x141a6a1ed: sub rcx, rdx
    rcx = v18972;

    // 0x141a6a1f0: mov rsi, r12
    rsi = v18656;

    // 0x141a6a1fb: or rax, rsi
    rax = v18986;

    // 0x141a6a1fe: or rax, r15
    rax = v19004;

    // 0x141a6a201: imul rax, rcx
    rax = v18976;

    // 0x141a6a205: add rax, rdx
    rax = v19018;

    // 0x141a6a20f: mov rax, r11
    rax = v18415;

    // 0x141a6a214: mov r11, qword ptr [rbp - 0x190]
    r11 = v7407;

    // 0x141a6a21e: add rcx, rcx
    rcx = v19047;

    // 0x141a6a221: mov rsi, rax
    rsi = v19041;

    // 0x141a6a224: mov r9, rax
    r9 = v19041;

    // 0x141a6a227: sub rsi, rcx
    rsi = v19062;

    // 0x141a6a22a: mov r14, qword ptr [rbp - 0x1e0]
    r14 = v4656;

    // 0x141a6a231: mov rax, r14
    rax = v19074;

    // 0x141a6a234: mov r10, qword ptr [rbp - 0x1b0]
    r10 = v4821;

    // 0x141a6a23b: add rax, r10
    rax = v19078;

    // 0x141a6a23e: mov r8, qword ptr [rbp - 0x128]
    r8 = v6336;

    // 0x141a6a245: add rax, r8
    rax = v19088;

    // 0x141a6a248: add rax, r11
    rax = v19045;

    // 0x141a6a24b: add rax, rsi
    rax = v19066;

    // 0x141a6a252: mov rdx, qword ptr [rbp - 0x188]
    rdx = v10327;

    // 0x141a6a25f: mov r15, rdx
    r15 = v19116;

    // 0x141a6a273: add rsi, rsi
    rsi = v19157;

    // 0x141a6a280: mov rcx, r10
    rcx = v19078;

    // 0x141a6a285: add rdi, rdi
    rdi = v19194;

    // 0x141a6a28f: add rax, r15
    rax = v19127;

    // 0x141a6a292: mov r8, qword ptr [rbp - 0x270]
    r8 = v7784;

    // 0x141a6a299: mov ecx, r8d
    rcx = t202;

    // 0x141a6a29c: add rcx, rax
    rcx = v19243;

    // 0x141a6a29f: add rdx, rdx
    rdx = v19225;

    // 0x141a6a2ab: sub rcx, rsi
    rcx = v19245;

    // 0x141a6a2ae: sub rcx, rdi
    rcx = v19292;

    // 0x141a6a2b1: sub rcx, rdx
    rcx = v19300;

    // 0x141a6a2b4: add rax, rax
    rax = v19285;

    // 0x141a6a2b7: sub rcx, rax
    rcx = v19308;

    // 0x141a6a2ba: mov rdx, qword ptr [rbp - 0x1d8]
    rdx = v11017;

    // 0x141a6a2c3: and edx, ecx
    rdx = t203;

    // 0x141a6a2c5: add rcx, rax
    rcx = t204;

    // 0x141a6a2c8: add rdx, rdx
    rdx = t205;

    // 0x141a6a2cb: sub rcx, rdx
    rcx = t206;

    // 0x141a6a2ce: mov eax, ecx
    rax = t207;

    // 0x141a6a2d0: and eax, 0x121bf95
    rax = t208;

    // 0x141a6a2d5: add rax, rax
    rax = t209;

    // 0x141a6a2d8: neg rax
    rax = t210;

    // 0x141a6a2db: add rcx, rax
    rcx = t211;

    // 0x141a6a2de: add rcx, 0x121bf95
    rcx = t212;

    // 0x141a6a2ef: mov r10, qword ptr [rbp - 0x278]
    r10 = v4482;

    // 0x141a6a2f6: and rax, r10
    rax = t213;

    // 0x141a6a303: and rcx, r12
    rcx = t214;

    // 0x141a6a306: or rcx, rax
    rcx = t215;

    // 0x141a6a313: imul r8, rcx
    r8 = t216;

    // 0x141a6a321: imul rdx, rcx
    rdx = t217;

    // 0x141a6a325: mov r15, r11
    r15 = v19045;

    // 0x141a6a328: mov r11, qword ptr [rbp - 0x258]
    r11 = v8795;

    // 0x141a6a32f: add r15, r11
    r15 = v19452;

    // 0x141a6a332: mov rcx, qword ptr [rbp - 0x320]
    rcx = v8624;

    // 0x141a6a339: add rcx, rcx
    rcx = v19462;

    // 0x141a6a33c: mov rdi, r15
    rdi = v19454;

    // 0x141a6a33f: sub rdi, rcx
    rdi = v19472;

    // 0x141a6a353: add rcx, rcx
    rcx = v19499;

    // 0x141a6a35c: lea rbx, [rdi + r9]
    rbx = v19514;

    // 0x141a6a367: mov rsi, rbx
    rsi = v19518;

    // 0x141a6a36a: sub rbx, rcx
    rbx = v19518;

    // 0x141a6a372: mov rax, qword ptr [rbp - 0x288]
    rax = v2938;

    // 0x141a6a388: mov r13, qword ptr [rbp - 0x1b8]
    r13 = v18134;

    // 0x141a6a38f: or r13, rax
    r13 = v19551;

    // 0x141a6a392: lea r14, [rdx + r10]
    r14 = t218;

    // 0x141a6a396: mov rcx, r14
    rcx = v19578;

    // 0x141a6a39d: sub rdx, rcx
    rdx = v19446;

    // 0x141a6a3a0: mov r10, qword ptr [rbp - 0x2f8]
    r10 = v13186;

    // 0x141a6a3a7: add r10, rdx
    r10 = t219;

    // 0x141a6a3aa: imul r10, qword ptr [rbp - 0x198]
    r10 = v19596;

    // 0x141a6a3b2: add rcx, r10
    rcx = v19604;

    // 0x141a6a3b5: add r8, rcx
    r8 = t220;

    // 0x141a6a3eb: or r9, rbx
    r9 = v19657;

    // 0x141a6a3fc: mov rsi, qword ptr [rbp - 0x278]
    rsi = v4482;

    // 0x141a6a403: imul rsi, rax
    rsi = t221;

    // 0x141a6a407: add r9, rdx
    r9 = t222;

    // 0x141a6a40a: add rsi, rdx
    rsi = t223;

    // 0x141a6a40d: sub r9, r10
    r9 = t224;

    // 0x141a6a410: sub rsi, r10
    rsi = t225;

    // 0x141a6a413: sub r14, rcx
    r14 = t226;

    // 0x141a6a416: mov r15, qword ptr [rbp - 0x78]
    r15 = v18362;

    // 0x141a6a41a: imul r9, r15
    r9 = v19755;

    // 0x141a6a41e: add r8, r9
    r8 = t227;

    // 0x141a6a421: sub rsi, r9
    rsi = t228;

    // 0x141a6a424: sub r14, r9
    r14 = t229;

    // 0x141a6a427: mov r12, qword ptr [rbp - 0x60]
    r12 = v18645;

    // 0x141a6a42b: imul rsi, r12
    rsi = v19793;

    // 0x141a6a42f: add r8, rsi
    r8 = t230;

    // 0x141a6a432: sub r14, rsi
    r14 = t231;

    // 0x141a6a435: mov rsi, qword ptr [rbp - 0x48]
    rsi = v18806;

    // 0x141a6a43d: mov r10, qword ptr [rbp - 0xc0]
    r10 = v2805;

    // 0x141a6a44d: mov rdx, qword ptr [rbp - 0x290]
    rdx = v3577;

    // 0x141a6a454: mov rax, rdx
    rax = v19856;

    // 0x141a6a457: shr rax, cl
    rax = t232;

    // 0x141a6a45a: add r14, r8
    r14 = v19815;

    // 0x141a6a46b: imul rcx, rax
    rcx = t233;

    // 0x141a6a46f: mov rax, rdx
    rax = v19856;

    // 0x141a6a472: sub rcx, rdx
    rcx = t234;

    // 0x141a6a475: imul rcx, r15
    rcx = v19885;

    // 0x141a6a479: imul r8, rdx
    r8 = t235;

    // 0x141a6a47d: sub r8, rcx
    r8 = t236;

    // 0x141a6a480: imul r8, r12
    r8 = v19901;

    // 0x141a6a484: add r8, rcx
    r8 = t237;

    // 0x141a6a487: add rax, r8
    rax = t238;

    // 0x141a6a48a: neg r8
    r8 = t239;

    // 0x141a6a491: add r8, rax
    r8 = v19921;

    // 0x141a6a494: mov eax, dword ptr [rbp - 0x180]
    rax = t240;

    // 0x141a6a49a: mov r11, qword ptr [rbp - 0x188]
    r11 = v10327;

    // 0x141a6a4a1: add rax, r11
    rax = v19950;

    // 0x141a6a4a4: mov rcx, qword ptr [rbp - 0x308]
    rcx = v11816;

    // 0x141a6a4ab: add rcx, rcx
    rcx = v19962;

    // 0x141a6a4ae: mov rdx, rax
    rdx = v19954;

    // 0x141a6a4b1: sub rdx, rcx
    rdx = v19972;

    // 0x141a6a4c3: and edi, edx
    rdi = t241;

    // 0x141a6a4c5: add rdi, rdi
    rdi = t242;

    // 0x141a6a4c8: mov rsi, rdx
    rsi = v19974;

    // 0x141a6a4d0: add rdx, rcx
    rdx = t243;

    // 0x141a6a4d3: mov rcx, rdx
    rcx = v20019;

    // 0x141a6a4d6: sub rcx, rdi
    rcx = t244;

    // 0x141a6a4e3: and rsi, r10
    rsi = t245;

    // 0x141a6a4e6: mov rdi, rdx
    rdi = v20019;

    // 0x141a6a4e9: and rdi, r10
    rdi = t246;

    // 0x141a6a4ec: shr rdx, 1
    rdx = t247;

    // 0x141a6a4f8: setb r9b
    r9 = t248;

    // 0x141a6a4fc: and rcx, r10
    rcx = t249;

    // 0x141a6a504: seta dl
    rdx = t250;

    // 0x141a6a50b: mov r10, qword ptr [rbp - 0x18]
    r10 = v18604;

    // 0x141a6a519: adc r9d, 0
    r9 = t251;

    // 0x141a6a520: sbb r9d, edx
    r9 = t252;

    // 0x141a6a523: shl r9, 0x21
    r9 = t253;

    // 0x141a6a527: or r9, rcx
    r9 = t254;

    // 0x141a6a538: imul rax, r9
    rax = t255;

    // 0x141a6a53c: mov rdx, qword ptr [rbp - 0x370]
    rdx = v4495;

    // 0x141a6a543: sub rax, rdx
    rax = t256;

    // 0x141a6a546: imul rax, r15
    rax = v20174;

    // 0x141a6a54a: imul rcx, rdx
    rcx = t257;

    // 0x141a6a54e: sub rcx, rax
    rcx = t258;

    // 0x141a6a551: imul rcx, r12
    rcx = v20190;

    // 0x141a6a555: add rcx, rax
    rcx = t259;

    // 0x141a6a558: add rdx, rcx
    rdx = t260;

    // 0x141a6a55b: neg rcx
    rcx = t261;

    // 0x141a6a55e: mov rdi, qword ptr [rbp - 0x48]
    rdi = v18806;

    // 0x141a6a566: add rcx, rdx
    rcx = v20210;

    // 0x141a6a573: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v2805;

    // 0x141a6a57d: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v2889;

    // 0x141a6a594: mov r9, r13
    r9 = v19571;

    // 0x141a6a59b: mov rsi, qword ptr [rbp - 0x300]
    rsi = v13076;

    // 0x141a6a5a5: sub rsi, r9
    rsi = v20279;

    // 0x141a6a5ab: imul rsi, qword ptr [rbp - 0x198]
    rsi = v20295;

    // 0x141a6a5b3: sub rdx, r9
    rdx = v20263;

    // 0x141a6a5cd: add r9, rax
    r9 = v20325;

    // 0x141a6a5d3: mov rax, rdi
    rax = v20226;

    // 0x141a6a5d6: mov rsi, qword ptr [rbp - 0x30]
    rsi = v18986;

    // 0x141a6a5da: or rax, rsi
    rax = v20362;

    // 0x141a6a5e5: add r9, rdx
    r9 = v20382;

    // 0x141a6a5e8: mov r10, qword ptr [rbp - 0x128]
    r10 = v6336;

    // 0x141a6a5ef: mov r12, qword ptr [rbp - 0x1b0]
    r12 = v4821;

    // 0x141a6a5f6: add r10, r12
    r10 = v20396;

    // 0x141a6a5f9: mov rsi, qword ptr [rbp - 0x348]
    rsi = v6316;

    // 0x141a6a600: add rsi, rsi
    rsi = v20406;

    // 0x141a6a603: mov rdx, r10
    rdx = v20398;

    // 0x141a6a606: sub rdx, rsi
    rdx = v20416;

    // 0x141a6a617: add rax, rax
    rax = v20443;

    // 0x141a6a61f: lea rdi, [rdx + rbx]
    rdi = v20458;

    // 0x141a6a62a: mov rsi, rdi
    rsi = v20462;

    // 0x141a6a62d: sub rdi, rax
    rdi = v20462;

    // 0x141a6a663: mov r12, qword ptr [rbp - 0x200]
    r12 = v2673;

    // 0x141a6a66a: mov rdx, qword ptr [rbp - 0x10]
    rdx = v18930;

    // 0x141a6a672: mov rdx, qword ptr [rbp - 0x208]
    rdx = v19022;

    // 0x141a6a69e: or rax, rdi
    rax = v20521;

    // 0x141a6a6b3: mov rax, qword ptr [rbp - 0x378]
    rax = v4508;

    // 0x141a6a6ba: sub rcx, rax
    rcx = v20667;

    // 0x141a6a6bd: imul rcx, qword ptr [rbp - 0x78]
    rcx = v20673;

    // 0x141a6a6c9: imul rdx, qword ptr [rbp - 0x60]
    rdx = v20689;

    // 0x141a6a6db: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v2805;

    // 0x141a6a6e5: add rax, rdx
    rax = v20701;

    // 0x141a6a6f6: mov r8, qword ptr [rbp - 0x298]
    r8 = v4521;

    // 0x141a6a6fd: mov rdi, r8
    rdi = v20755;

    // 0x141a6a700: shr rdi, cl
    rdi = t262;

    // 0x141a6a703: add rdx, rax
    rdx = v20720;

    // 0x141a6a718: imul r12, rdi
    r12 = t263;

    // 0x141a6a726: imul rcx, rdi
    rcx = t264;

    // 0x141a6a72a: add rcx, r8
    rcx = t265;

    // 0x141a6a72d: mov rdx, qword ptr [rbp - 0x210]
    rdx = v4547;

    // 0x141a6a734: sub rdx, r11
    rdx = t266;

    // 0x141a6a741: add rdx, rax
    rdx = t267;

    // 0x141a6a759: sub rsi, r13
    rsi = v20844;

    // 0x141a6a769: mov rax, qword ptr [rbp - 0x88]
    rax = v19551;

    // 0x141a6a770: or rax, qword ptr [rbp - 0x30]
    rax = v18986;

    // 0x141a6a774: mov rdi, qword ptr [rbp - 0x198]
    rdi = v18194;

    // 0x141a6a77b: imul rdx, rdi
    rdx = v20866;

    // 0x141a6a790: mov r8, qword ptr [rbp - 0x2a8]
    r8 = v3301;

    // 0x141a6a7a5: add rsi, r15
    rsi = v20905;

    // 0x141a6a7a8: mov r14, qword ptr [rbp - 0x130]
    r14 = v18072;

    // 0x141a6a7af: imul rsi, r14
    rsi = v20907;

    // 0x141a6a7c3: mov r10, qword ptr [rbp - 0x1b8]
    r10 = v18134;

    // 0x141a6a7ce: sub r15, r9
    r15 = v20921;

    // 0x141a6a7de: imul rbx, rdi
    rbx = v20955;

    // 0x141a6a7e2: or rdi, r10
    rdi = v20883;

    // 0x141a6a7e8: mov r11, qword ptr [rbp - 0x48]
    r11 = v18806;

    // 0x141a6a7ec: or rdi, r11
    rdi = v20974;

    // 0x141a6a7ef: imul rdi, rcx
    rdi = v20797;

    // 0x141a6a7f3: add rdi, r12
    rdi = t268;

    // 0x141a6a7f6: mov r12, qword ptr [rbp - 0x200]
    r12 = v2673;

    // 0x141a6a805: mov rax, qword ptr [rbp - 0x210]
    rax = v20817;

    // 0x141a6a80c: sub rax, r13
    rax = v21015;

    // 0x141a6a80f: sub rax, rdx
    rax = t269;

    // 0x141a6a812: imul rax, qword ptr [rbp - 0x18]
    rax = v21025;

    // 0x141a6a817: add r13, qword ptr [rbp - 0xb8]
    r13 = v20325;

    // 0x141a6a821: add r13, rax
    r13 = t270;

    // 0x141a6a848: sub rcx, rax
    rcx = v21086;

    // 0x141a6a84b: imul rcx, r14
    rcx = v21088;

    // 0x141a6a84f: add rcx, rax
    rcx = v21096;

    // 0x141a6a852: mov rdx, qword ptr [rbp - 0x138]
    rdx = v18034;

    // 0x141a6a87a: sub rdi, rax
    rdi = v21134;

    // 0x141a6a87d: imul rdi, qword ptr [rbp - 0x78]
    rdi = v21142;

    // 0x141a6a882: mov rdx, qword ptr [rbp - 0x40]
    rdx = v18333;

    // 0x141a6a889: sub rdx, rax
    rdx = v21156;

    // 0x141a6a88f: mov r8, rdx
    r8 = v21172;

    // 0x141a6a8ab: add rcx, rax
    rcx = v21196;

    // 0x141a6a8be: add rax, rdx
    rax = v21222;

    // 0x141a6a8d9: imul rax, qword ptr [rbp - 0x30]
    rax = v21259;

    // 0x141a6a8e1: mov rcx, rax
    rcx = v21267;

    // 0x141a6a8fc: add rsi, r9
    rsi = v21295;

    // 0x141a6a905: add rsi, rax
    rsi = v21319;

    // 0x141a6a920: pop rbp
    rbp = v2057;

    // 0x140bff6cd: mov rbp, rsp
    rbp = v21366;

    // 0x140bff6d0: sub rsp, 0x198
    rsp = 0x7fff001fec98;

    // 0x140bff6d7: mov rax, qword ptr [r12]
    rax = v20571;

    // 0x140bff6e2: mov rax, qword ptr [r12 + 8]
    rax = v20584;

    // 0x140bff6eb: mov rax, qword ptr [r12 + 0x30]
    rax = v19867;

    // 0x140bff6f7: mov rax, qword ptr [r12 + 0x50]
    rax = v19941;

    // 0x140bff703: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x140bff70f: mov r13, qword ptr [r12 + 0x198]
    r13 = v21230;

    // 0x140bff736: mov r8, rax
    r8 = v21481;

    // 0x140bff744: mov rdx, rax
    rdx = v21496;

    // 0x140bff747: mov rdi, rax
    rdi = v21496;

    // 0x140bff761: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x140bff76d: imul rsi, r8
    rsi = v21531;

    // 0x140bff777: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x140bff77f: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v20232;

    // 0x140bff78e: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v20386;

    // 0x140bff79d: mov rdx, qword ptr [r12 + 0x128]
    rdx = v20766;

    // 0x140bff7ac: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x140bff7b8: mov rdx, qword ptr [r12 + 0x170]
    rdx = v21053;

    // 0x140bff7d1: mov rcx, qword ptr [rdx + rcx]
    rcx = v18194;

    // 0x140bff7eb: mov rsi, rdx
    rsi = v21671;

    // 0x140bff7f9: mov r8, rax
    r8 = v21572;

    // 0x140bff7fc: mov rdx, rdi
    rdx = v21500;

    // 0x140bff84e: imul rdi, rsi
    rdi = v21739;

    // 0x140bff949: mov rdx, rcx
    rdx = v22171;

    // 0x140bff94c: mov rsi, rcx
    rsi = v22171;

    // 0x140bff956: mov rcx, rdx
    rcx = v22186;

    // 0x140bff95d: mov rdi, rdx
    rdi = v22186;

    // 0x140bff978: mov rdx, rsi
    rdx = v22177;

    // 0x140bff982: mov rcx, rdx
    rcx = v22237;

    // 0x140bff989: mov r12, rdx
    r12 = v22237;

    // 0x140bff996: imul r12, rax
    r12 = 0x25f675005930f156;

    // 0x140bff9a7: mov rdx, rsi
    rdx = v22177;

    // 0x140bff9b5: mov rcx, rdx
    rcx = v22306;

    // 0x140bff9bc: mov r14, rdx
    r14 = v22306;

    // 0x140bff9f9: or rax, rcx
    rax = v22337;

    // 0x140bffa0a: mov rdx, rsi
    rdx = v22177;

    // 0x140bffa14: mov rcx, rdx
    rcx = v22414;

    // 0x140bffa1b: mov rbx, rdx
    rbx = v22414;

    // 0x140bffa46: mov rcx, rax
    rcx = v22475;

    // 0x140bffa5e: imul r10, rcx
    r10 = v21784;

    // 0x140bffa65: mov r11, rax
    r11 = v22517;

    // 0x140bffa93: mov rdx, qword ptr [rbp - 0x70]
    rdx = v21641;

    // 0x140bffa97: mov r10, rdx
    r10 = v22559;

    // 0x140bffaa1: mov rcx, r10
    rcx = v22570;

    // 0x140bffaa8: mov rsi, r10
    rsi = v22570;

    // 0x140bffabc: mov r8, rdx
    r8 = v22559;

    // 0x140bffabf: mov rbx, rdx
    rbx = v22559;

    // 0x140bffac9: mov rcx, r8
    rcx = v22612;

    // 0x140bffad0: mov rdx, r8
    rdx = v22612;

    // 0x140bffaf8: mov r8, rax
    r8 = v22672;

    // 0x140bffb0c: mov rsi, rbx
    rsi = v22603;

    // 0x140bffb0f: mov r9, rbx
    r9 = v22603;

    // 0x140bffb19: mov rcx, rsi
    rcx = v22705;

    // 0x140bffb20: mov rdi, rsi
    rdi = v22705;

    // 0x140bffb48: mov r15, qword ptr [rbp - 0x20]
    r15 = v21671;

    // 0x140bffb4c: imul r11, r15
    r11 = v22525;

    // 0x140bffb6b: mov r11, qword ptr [rbp - 0x40]
    r11 = v21440;

    // 0x140bffb91: mov r8, r9
    r8 = v22696;

    // 0x140bffb9b: mov rcx, r8
    rcx = v22847;

    // 0x140bffba2: mov r14, r8
    r14 = v22847;

    // 0x140bffbd4: mov rbx, rax
    rbx = v22918;

    // 0x140bffc04: sub rsi, r9
    rsi = v22929;

    // 0x140bffc07: add r9, rdi
    r9 = v22791;

    // 0x140bffc0a: imul rsi, qword ptr [rbp - 8]
    rsi = v22979;

    // 0x140bffc22: imul rcx, qword ptr [rbp - 0x58]
    rcx = v22956;

    // 0x140bffc30: mov r8, r15
    r8 = v22772;

    // 0x140bffc33: imul rdi, r15
    rdi = v23029;

    // 0x140bffc5b: mov r15, r13
    r15 = v21453;

    // 0x140bffc82: imul rsi, r8
    rsi = v23108;

    // 0x140bffc9e: imul rcx, qword ptr [rbp - 0x50]
    rcx = t271;

    // 0x140bffcad: mov rax, rcx
    rax = v23161;

    // 0x140bffcb0: mov r9, rcx
    r9 = v23161;

    // 0x140bffcb3: xor rax, rsi
    rax = t272;

    // 0x140bffcb6: imul rax, rsi
    rax = t273;

    // 0x140bffcba: mov rcx, rax
    rcx = v23178;

    // 0x140bffcbd: shr rcx, 0x3c
    rcx = t274;

    // 0x140bffcc1: mov rdi, rax
    rdi = v23178;

    // 0x140bffcc4: shr rdi, 0x20
    rdi = t275;

    // 0x140bffcc8: shr rdi, cl
    rdi = t276;

    // 0x140bffccb: xor rdi, rax
    rdi = t277;

    // 0x140bffcce: mov r10, rdi
    r10 = v23207;

    // 0x140bffcdb: mov r8, r9
    r8 = v23169;

    // 0x140bffcde: xor r8, rdi
    r8 = t278;

    // 0x140bffce1: imul r8, rdi
    r8 = t279;

    // 0x140bffce5: mov rcx, r8
    rcx = v23227;

    // 0x140bffce8: shr rcx, 0x3c
    rcx = t280;

    // 0x140bffcec: mov rax, r8
    rax = v23227;

    // 0x140bffcef: shr rax, 0x20
    rax = t281;

    // 0x140bffcf3: shr rax, cl
    rax = t282;

    // 0x140bffcf6: imul r10, rsi
    r10 = t283;

    // 0x140bffcfa: xor rax, r8
    rax = t284;

    // 0x140bffcfd: imul rax, rdi
    rax = t285;

    // 0x140bffd0b: mov rdi, r9
    rdi = v23169;

    // 0x140bffd0e: mov r14, r9
    r14 = v23169;

    // 0x140bffd11: xor rdi, rsi
    rdi = t286;

    // 0x140bffd14: imul rdi, rsi
    rdi = t287;

    // 0x140bffd18: mov rcx, rdi
    rcx = v23284;

    // 0x140bffd1b: shr rcx, 0x3c
    rcx = t288;

    // 0x140bffd1f: mov r9, rdi
    r9 = v23284;

    // 0x140bffd22: shr r9, 0x20
    r9 = t289;

    // 0x140bffd26: shr r9, cl
    r9 = t290;

    // 0x140bffd29: xor r9, rdi
    r9 = t291;

    // 0x140bffd2c: imul r9, rsi
    r9 = t292;

    // 0x140bffd30: xor r9, rax
    r9 = t293;

    // 0x140bffd3d: xor r8, r9
    r8 = t294;

    // 0x140bffd4a: mov rdi, r14
    rdi = v23275;

    // 0x140bffd54: xor rdi, rsi
    rdi = t295;

    // 0x140bffd57: imul rdi, rsi
    rdi = t296;

    // 0x140bffd5b: mov rcx, rdi
    rcx = v23362;

    // 0x140bffd5e: shr rcx, 0x3c
    rcx = t297;

    // 0x140bffd62: mov r9, rdi
    r9 = v23362;

    // 0x140bffd65: shr r9, 0x20
    r9 = t298;

    // 0x140bffd69: shr r9, cl
    r9 = t299;

    // 0x140bffd6c: xor r9, rdi
    r9 = t300;

    // 0x140bffd6f: imul r9, rsi
    r9 = t301;

    // 0x140bffd73: xor r9, rax
    r9 = t302;

    // 0x140bffd80: xor rcx, r9
    rcx = t303;

    // 0x140bffd83: xor r10, rax
    r10 = t304;

    // 0x140bffd97: add rsi, r10
    rsi = t305;

    // 0x140bffd9c: or rcx, r8
    rcx = t306;

    // 0x140bffd9f: sete dil
    rdi = t307;

    // 0x140bffdad: mov r9, r14
    r9 = v23275;

    // 0x140bffdb0: xor r9, r8
    r9 = t308;

    // 0x140bffdb3: imul r9, r8
    r9 = t309;

    // 0x140bffdb7: mov rcx, r9
    rcx = v23473;

    // 0x140bffdba: shr rcx, 0x3c
    rcx = t310;

    // 0x140bffdbe: mov r10, r9
    r10 = v23473;

    // 0x140bffdc1: shr r10, 0x20
    r10 = t311;

    // 0x140bffdc5: shr r10, cl
    r10 = t312;

    // 0x140bffdc8: xor r10, r9
    r10 = t313;

    // 0x140bffdcb: imul r10, r8
    r10 = t314;

    // 0x140bffdcf: xor r10, rax
    r10 = t315;

    // 0x140bffde4: sete al
    rax = t316;

    // 0x140bffde7: and eax, edi
    rax = t317;

    // 0x140bffde9: mov r8, rax
    r8 = v23535;

    // 0x140bffdfa: mov rdi, qword ptr [rbp - 0x70]
    rdi = v21641;

    // 0x140bffe05: mov rcx, rdi
    rcx = v23566;

    // 0x140bffe0c: mov r9, rdi
    r9 = v23566;

    // 0x140bffe27: imul rsi, r8
    rsi = t318;

    // 0x140bffe2b: mov rax, r9
    rax = v23606;

    // 0x140bffe2e: sub rax, rsi
    rax = t319;

    // 0x140bffe3b: add r11, rax
    r11 = t320;

    // 0x140bffe4c: mov r13, qword ptr [rbp - 0x30]
    r13 = v21539;

    // 0x140bffe50: mov rdi, r13
    rdi = v23654;

    // 0x140bffe53: xor rdi, rdx
    rdi = t321;

    // 0x140bffe56: imul rdi, rdx
    rdi = t322;

    // 0x140bffe5a: mov rcx, rdi
    rcx = v23665;

    // 0x140bffe5d: shr rcx, 0x3c
    rcx = t323;

    // 0x140bffe61: mov rax, rdi
    rax = v23665;

    // 0x140bffe64: shr rax, 0x20
    rax = t324;

    // 0x140bffe68: shr rax, cl
    rax = t325;

    // 0x140bffe6b: add r11, rsi
    r11 = v23624;

    // 0x140bffe6e: xor rax, rdi
    rax = t326;

    // 0x140bffe71: imul rax, rdx
    rax = t327;

    // 0x140bffe7f: mov rsi, r13
    rsi = v23654;

    // 0x140bffe82: xor rsi, rdx
    rsi = t328;

    // 0x140bffe85: imul rsi, rdx
    rsi = t329;

    // 0x140bffe89: mov rcx, rsi
    rcx = v23724;

    // 0x140bffe8c: shr rcx, 0x3c
    rcx = t330;

    // 0x140bffe90: mov rdi, rsi
    rdi = v23724;

    // 0x140bffe93: shr rdi, 0x20
    rdi = t331;

    // 0x140bffe97: shr rdi, cl
    rdi = t332;

    // 0x140bffe9a: xor rdi, rsi
    rdi = t333;

    // 0x140bffe9d: imul rdi, rdx
    rdi = t334;

    // 0x140bffea1: xor rdi, rax
    rdi = t335;

    // 0x140bffeae: xor rdx, rdi
    rdx = t336;

    // 0x140bffebb: mov r8, r13
    r8 = v23654;

    // 0x140bffebe: xor r8, rdi
    r8 = t337;

    // 0x140bffec1: imul r8, rdi
    r8 = t338;

    // 0x140bffec5: mov rcx, r8
    rcx = v23791;

    // 0x140bffec8: shr rcx, 0x3c
    rcx = t339;

    // 0x140bffecc: mov rsi, r8
    rsi = v23791;

    // 0x140bffecf: shr rsi, 0x20
    rsi = t340;

    // 0x140bffed3: shr rsi, cl
    rsi = t341;

    // 0x140bffed6: xor rsi, r8
    rsi = t342;

    // 0x140bffed9: imul rsi, rdi
    rsi = t343;

    // 0x140bffedd: xor rsi, rax
    rsi = t344;

    // 0x140bffeea: mov r8, r13
    r8 = v23654;

    // 0x140bffeed: mov r10, r13
    r10 = v23654;

    // 0x140bffef0: xor r8, rdi
    r8 = t345;

    // 0x140bffef3: imul r8, rdi
    r8 = t346;

    // 0x140bffef7: mov rcx, r8
    rcx = v23851;

    // 0x140bffefa: shr rcx, 0x3c
    rcx = t347;

    // 0x140bffefe: mov r9, r8
    r9 = v23851;

    // 0x140bfff01: shr r9, 0x20
    r9 = t348;

    // 0x140bfff05: shr r9, cl
    r9 = t349;

    // 0x140bfff12: xor rcx, rsi
    rcx = t350;

    // 0x140bfff15: or rcx, rdx
    rcx = t351;

    // 0x140bfff18: xor r9, r8
    r9 = t352;

    // 0x140bfff1b: imul r9, rdi
    r9 = t353;

    // 0x140bfff1f: xor r9, rax
    r9 = t354;

    // 0x140bfff2c: xor rdx, r9
    rdx = t355;

    // 0x140bfff2f: mov rsi, r15
    rsi = v23096;

    // 0x140bfff3b: mov r8, qword ptr [rbp - 8]
    r8 = v21481;

    // 0x140bfff50: sub r13, r11
    r13 = t356;

    // 0x140bfff53: imul r13, rdi
    r13 = v23960;

    // 0x140bfff57: or rdx, rcx
    rdx = t357;

    // 0x140bfff5f: sete cl
    rcx = t358;

    // 0x140bfff62: and ecx, r8d
    rcx = t359;

    // 0x140bfff65: mov r8, rcx
    r8 = v23984;

    // 0x140bfff76: mov rdi, r10
    rdi = v23842;

    // 0x140bfff79: xor rdi, rdx
    rdi = t360;

    // 0x140bfff7c: imul rdi, rdx
    rdi = t361;

    // 0x140bfff80: mov rcx, rdi
    rcx = v24015;

    // 0x140bfff83: shr rcx, 0x3c
    rcx = t362;

    // 0x140bfff87: mov r9, rdi
    r9 = v24015;

    // 0x140bfff8a: shr r9, 0x20
    r9 = t363;

    // 0x140bfff8e: shr r9, cl
    r9 = t364;

    // 0x140bfff91: xor r9, rdi
    r9 = t365;

    // 0x140bfff94: imul r9, rdx
    r9 = t366;

    // 0x140bfff98: xor r9, rax
    r9 = t367;

    // 0x140bfffa2: mov rax, r9
    rax = v24055;

    // 0x140bfffa5: sub rax, r11
    rax = t368;

    // 0x140bfffa8: sub rax, r13
    rax = t369;

    // 0x140bfffb5: add r15, rax
    r15 = t370;

    // 0x140bfffc2: mov rdi, qword ptr [rbp - 0x18]
    rdi = v22177;

    // 0x140bfffcd: mov rcx, rdi
    rcx = v24112;

    // 0x140bfffd4: mov r9, rdi
    r9 = v24112;

    // 0x140bfffe5: xor r9, r12
    r9 = 0x9a76635e217e07c5;

    // 0x140bfffef: imul r15, r8
    r15 = t371;

    // 0x140bffff3: mov rdx, qword ptr [rbp - 0x20]
    rdx = v21671;

    // 0x140bffff9: and cl, sil
    rcx = 0x1;

    // 0x140bffffc: lea rax, [r15 + r13]
    rax = t372;

    // 0x140c00004: lea rdi, [rax + r11]
    rdi = t373;

    // 0x140c00012: sub rsi, rdi
    rsi = t374;

    // 0x140c00015: movzx eax, cl
    rax = 0x1;

    // 0x14043e4c1: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0xe4;
    *(uint64_t*)0x7fff001fee38 = 0x14043e4c6;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t375;
    *(uint8_t*)0x7fff001fee4e = t376;
    *(uint8_t*)0x7fff001fee4d = t377;
    *(uint8_t*)0x7fff001fee4c = t378;
    *(uint8_t*)0x7fff001fee4b = t379;
    *(uint8_t*)0x7fff001fee4a = t380;
    *(uint8_t*)0x7fff001fee49 = t381;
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
    *(uint8_t*)0x7fff001fee77 = t382;
    *(uint8_t*)0x7fff001fee76 = t383;
    *(uint8_t*)0x7fff001fee75 = t384;
    *(uint8_t*)0x7fff001fee74 = t385;
    *(uint8_t*)0x7fff001fee73 = t386;
    *(uint8_t*)0x7fff001fee72 = t387;
    *(uint8_t*)0x7fff001fee71 = t388;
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
    *(uint8_t*)0x7fff001fee97 = t389;
    *(uint8_t*)0x7fff001fee96 = t390;
    *(uint8_t*)0x7fff001fee95 = t391;
    *(uint8_t*)0x7fff001fee94 = t392;
    *(uint8_t*)0x7fff001fee93 = t393;
    *(uint8_t*)0x7fff001fee92 = t394;
    *(uint8_t*)0x7fff001fee91 = t395;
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
    *(uint8_t*)0x7fff001feecf = t396;
    *(uint8_t*)0x7fff001feece = t397;
    *(uint8_t*)0x7fff001feecd = t398;
    *(uint8_t*)0x7fff001feecc = t399;
    *(uint8_t*)0x7fff001feecb = t400;
    *(uint8_t*)0x7fff001feeca = t401;
    *(uint8_t*)0x7fff001feec9 = t402;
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
    *(uint8_t*)0x7fff001fee27 = t403;
    *(uint8_t*)0x7fff001fee26 = t404;
    *(uint8_t*)0x7fff001fee25 = t405;
    *(uint8_t*)0x7fff001fee24 = t406;
    *(uint8_t*)0x7fff001fee23 = t407;
    *(uint8_t*)0x7fff001fee22 = t408;
    *(uint8_t*)0x7fff001fee21 = t409;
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
    *(uint8_t*)0x7fff001fef2f = t410;
    *(uint8_t*)0x7fff001fef2e = t411;
    *(uint8_t*)0x7fff001fef2d = t412;
    *(uint8_t*)0x7fff001fef2c = t413;
    *(uint8_t*)0x7fff001fef2b = t414;
    *(uint8_t*)0x7fff001fef2a = t415;
    *(uint8_t*)0x7fff001fef29 = t416;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t417;
    *(uint8_t*)0x7fff001fef3e = t418;
    *(uint8_t*)0x7fff001fef3d = t419;
    *(uint8_t*)0x7fff001fef3c = t420;
    *(uint8_t*)0x7fff001fef3b = t421;
    *(uint8_t*)0x7fff001fef3a = t422;
    *(uint8_t*)0x7fff001fef39 = t423;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t424;
    *(uint8_t*)0x7fff001fef46 = t425;
    *(uint8_t*)0x7fff001fef45 = t426;
    *(uint8_t*)0x7fff001fef44 = t427;
    *(uint8_t*)0x7fff001fef43 = t428;
    *(uint8_t*)0x7fff001fef42 = t429;
    *(uint8_t*)0x7fff001fef41 = t430;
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
    *(uint8_t*)0x7fff001fef67 = t431;
    *(uint8_t*)0x7fff001fef66 = t432;
    *(uint8_t*)0x7fff001fef65 = t433;
    *(uint8_t*)0x7fff001fef64 = t434;
    *(uint8_t*)0x7fff001fef63 = t435;
    *(uint8_t*)0x7fff001fef62 = t436;
    *(uint8_t*)0x7fff001fef61 = t437;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t438;
    *(uint8_t*)0x7fff001fef96 = t439;
    *(uint8_t*)0x7fff001fef95 = t440;
    *(uint8_t*)0x7fff001fef94 = t441;
    *(uint8_t*)0x7fff001fef93 = t442;
    *(uint8_t*)0x7fff001fef92 = t443;
    *(uint8_t*)0x7fff001fef91 = t444;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t445;
    *(uint8_t*)0x7fff001fef9e = t446;
    *(uint8_t*)0x7fff001fef9d = t447;
    *(uint8_t*)0x7fff001fef9c = t448;
    *(uint8_t*)0x7fff001fef9b = t449;
    *(uint8_t*)0x7fff001fef9a = t450;
    *(uint8_t*)0x7fff001fef99 = t451;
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
    *(uint8_t*)0x7fff001fefb7 = t452;
    *(uint8_t*)0x7fff001fefb6 = t453;
    *(uint8_t*)0x7fff001fefb5 = t454;
    *(uint8_t*)0x7fff001fefb4 = t455;
    *(uint8_t*)0x7fff001fefb3 = t456;
    *(uint8_t*)0x7fff001fefb2 = t457;
    *(uint8_t*)0x7fff001fefb1 = t458;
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

    // 0x14043e4d0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1428ff5b4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1428ff5c5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141a67244: push rbp
    *(uint8_t*)0x7fff001fee37 = t431;
    *(uint8_t*)0x7fff001fee36 = t432;
    *(uint8_t*)0x7fff001fee35 = t433;
    *(uint8_t*)0x7fff001fee34 = t434;
    *(uint8_t*)0x7fff001fee33 = t435;
    *(uint8_t*)0x7fff001fee32 = t436;
    *(uint8_t*)0x7fff001fee31 = t437;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141a6724f: mov qword ptr [rbp - 0x200], r12
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x7f;
    *(uint8_t*)0x7fff001fec34 = 0xff;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x1f;
    *(uint8_t*)0x7fff001fec31 = 0xee;
    *(uint64_t*)0x7fff001fec30 = v2673;

    // 0x141a6727a: mov qword ptr [rbp - 0x280], rdi
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x7f;
    *(uint8_t*)0x7fff001febb4 = 0xff;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x1f;
    *(uint8_t*)0x7fff001febb1 = 0xf0;
    *(uint64_t*)0x7fff001febb0 = v2803;

    // 0x141a672a0: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x31135cc2db2dafe4;

    // 0x141a672a9: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v2874;

    // 0x141a672c1: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x95be6f08353b5a48;

    // 0x141a672c7: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v2908;

    // 0x141a672d7: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x95be6f08353b5a47;

    // 0x141a672e1: mov qword ptr [rbp - 0x288], rsi
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v2938;

    // 0x141a6731d: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v3003;

    // 0x141a67399: mov qword ptr [rbp - 0x358], r10
    *(uint8_t*)0x7fff001feadf = 0xf8;
    *(uint8_t*)0x7fff001feade = 0x4d;
    *(uint8_t*)0x7fff001feadd = 0xa2;
    *(uint8_t*)0x7fff001feadc = 0xc6;
    *(uint8_t*)0x7fff001feadb = 0xb;
    *(uint8_t*)0x7fff001feada = 0x4b;
    *(uint8_t*)0x7fff001fead9 = 0xd4;
    *(uint64_t*)0x7fff001fead8 = v3091;

    // 0x141a673b0: mov qword ptr [rbp - 0xa8], r9
    *(uint64_t*)0x7fff001fed88 = v3180;

    // 0x141a673bb: mov qword ptr [rbp - 0x60], rbx
    *(uint64_t*)0x7fff001fedd0 = v3198;

    // 0x141a67400: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x55f6b6b2e240f899;

    // 0x141a67410: mov qword ptr [rbp - 0x2a8], rcx
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint64_t*)0x7fff001feb88 = v3301;

    // 0x141a674d8: mov qword ptr [rbp - 0x340], rax
    *(uint8_t*)0x7fff001feaf7 = 0xfb;
    *(uint8_t*)0x7fff001feaf6 = 0x7;
    *(uint8_t*)0x7fff001feaf5 = 0x7e;
    *(uint8_t*)0x7fff001feaf4 = 0x1a;
    *(uint8_t*)0x7fff001feaf3 = 0x20;
    *(uint8_t*)0x7fff001feaf2 = 0x98;
    *(uint8_t*)0x7fff001feaf1 = 0x6;
    *(uint64_t*)0x7fff001feaf0 = v3452;

    // 0x141a67505: mov qword ptr [rbp - 0x380], rdx
    *(uint8_t*)0x7fff001feab7 = 0x0;
    *(uint8_t*)0x7fff001feab6 = 0x0;
    *(uint8_t*)0x7fff001feab5 = 0x0;
    *(uint8_t*)0x7fff001feab4 = 0x1;
    *(uint8_t*)0x7fff001feab3 = 0x40;
    *(uint8_t*)0x7fff001feab2 = 0x0;
    *(uint8_t*)0x7fff001feab1 = 0x3d;
    *(uint64_t*)0x7fff001feab0 = v3558;

    // 0x141a67511: mov qword ptr [rbp - 0x290], r12
    *(uint8_t*)0x7fff001feba7 = t459;
    *(uint8_t*)0x7fff001feba6 = t460;
    *(uint8_t*)0x7fff001feba5 = t461;
    *(uint8_t*)0x7fff001feba4 = t462;
    *(uint8_t*)0x7fff001feba3 = t463;
    *(uint8_t*)0x7fff001feba2 = t464;
    *(uint8_t*)0x7fff001feba1 = t465;
    *(uint64_t*)0x7fff001feba0 = v3577;

    // 0x141a67565: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xb8e268cdcb875526;

    // 0x141a67572: mov qword ptr [rbp - 0x1b8], rdx
    *(uint64_t*)0x7fff001fec78 = v3692;

    // 0x141a675e9: mov qword ptr [rbp - 0x368], rcx
    *(uint8_t*)0x7fff001feacf = 0x0;
    *(uint8_t*)0x7fff001feace = 0x0;
    *(uint8_t*)0x7fff001feacd = 0x0;
    *(uint8_t*)0x7fff001feacc = 0x0;
    *(uint8_t*)0x7fff001feacb = 0x0;
    *(uint8_t*)0x7fff001feaca = 0x0;
    *(uint8_t*)0x7fff001feac9 = 0x0;
    *(uint64_t*)0x7fff001feac8 = v3837;

    // 0x141a675fd: mov qword ptr [rbp - 0x330], r14
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x0;
    *(uint8_t*)0x7fff001feb01 = 0x0;
    *(uint64_t*)0x7fff001feb00 = v3356;

    // 0x141a6762c: mov qword ptr [rbp - 0x338], rbx
    *(uint8_t*)0x7fff001feaff = 0x3d;
    *(uint8_t*)0x7fff001feafe = 0x3;
    *(uint8_t*)0x7fff001feafd = 0x26;
    *(uint8_t*)0x7fff001feafc = 0x9;
    *(uint8_t*)0x7fff001feafb = 0x0;
    *(uint8_t*)0x7fff001feafa = 0x37;
    *(uint8_t*)0x7fff001feaf9 = 0x4d;
    *(uint64_t*)0x7fff001feaf8 = v3819;

    // 0x141a67647: mov qword ptr [rbp - 0x208], r9
    *(uint64_t*)0x7fff001fec28 = v3950;

    // 0x141a67692: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a67699: mov qword ptr [rbp - 0x360], r8
    *(uint8_t*)0x7fff001fead7 = 0x0;
    *(uint8_t*)0x7fff001fead6 = 0x0;
    *(uint8_t*)0x7fff001fead5 = 0x0;
    *(uint8_t*)0x7fff001fead4 = 0x0;
    *(uint8_t*)0x7fff001fead3 = 0x0;
    *(uint8_t*)0x7fff001fead2 = 0x0;
    *(uint8_t*)0x7fff001fead1 = 0x0;
    *(uint64_t*)0x7fff001fead0 = v4054;

    // 0x141a676aa: mov qword ptr [rbp - 0x198], rcx
    *(uint64_t*)0x7fff001fec98 = v4071;

    // 0x141a676c8: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4109;

    // 0x141a6778b: mov qword ptr [rbp - 0x328], rax
    *(uint8_t*)0x7fff001feb0f = 0x18;
    *(uint8_t*)0x7fff001feb0e = 0x81;
    *(uint8_t*)0x7fff001feb0d = 0x0;
    *(uint8_t*)0x7fff001feb0c = 0xfc;
    *(uint8_t*)0x7fff001feb0b = 0x12;
    *(uint8_t*)0x7fff001feb0a = 0x12;
    *(uint8_t*)0x7fff001feb09 = 0x8a;
    *(uint64_t*)0x7fff001feb08 = v4255;

    // 0x141a677eb: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a677f8: mov qword ptr [rbp - 0x2a0], rcx
    *(uint8_t*)0x7fff001feb97 = 0xe6;
    *(uint8_t*)0x7fff001feb96 = 0xe8;
    *(uint8_t*)0x7fff001feb95 = 0x84;
    *(uint8_t*)0x7fff001feb94 = 0x79;
    *(uint8_t*)0x7fff001feb93 = 0x4b;
    *(uint8_t*)0x7fff001feb92 = 0x4e;
    *(uint8_t*)0x7fff001feb91 = 0xb5;
    *(uint64_t*)0x7fff001feb90 = v4456;

    // 0x141a67803: mov qword ptr [rbp - 0x350], rcx
    *(uint8_t*)0x7fff001feae7 = t466;
    *(uint8_t*)0x7fff001feae6 = t467;
    *(uint8_t*)0x7fff001feae5 = t468;
    *(uint8_t*)0x7fff001feae4 = t469;
    *(uint8_t*)0x7fff001feae3 = t470;
    *(uint8_t*)0x7fff001feae2 = t471;
    *(uint8_t*)0x7fff001feae1 = t472;
    *(uint64_t*)0x7fff001feae0 = v4469;

    // 0x141a6780e: mov qword ptr [rbp - 0x278], rcx
    *(uint8_t*)0x7fff001febbf = t473;
    *(uint8_t*)0x7fff001febbe = t474;
    *(uint8_t*)0x7fff001febbd = t475;
    *(uint8_t*)0x7fff001febbc = t476;
    *(uint8_t*)0x7fff001febbb = t477;
    *(uint8_t*)0x7fff001febba = t478;
    *(uint8_t*)0x7fff001febb9 = t479;
    *(uint64_t*)0x7fff001febb8 = v4482;

    // 0x141a6781c: mov qword ptr [rbp - 0x370], rcx
    *(uint8_t*)0x7fff001feac7 = t480;
    *(uint8_t*)0x7fff001feac6 = t481;
    *(uint8_t*)0x7fff001feac5 = t482;
    *(uint8_t*)0x7fff001feac4 = t483;
    *(uint8_t*)0x7fff001feac3 = t484;
    *(uint8_t*)0x7fff001feac2 = t485;
    *(uint8_t*)0x7fff001feac1 = t486;
    *(uint64_t*)0x7fff001feac0 = v4495;

    // 0x141a6782a: mov qword ptr [rbp - 0x378], rcx
    *(uint8_t*)0x7fff001feabf = 0x0;
    *(uint8_t*)0x7fff001feabe = 0x0;
    *(uint8_t*)0x7fff001feabd = 0x0;
    *(uint8_t*)0x7fff001feabc = 0x0;
    *(uint8_t*)0x7fff001feabb = 0x0;
    *(uint8_t*)0x7fff001feaba = 0x0;
    *(uint8_t*)0x7fff001feab9 = 0x0;
    *(uint64_t*)0x7fff001feab8 = v4508;

    // 0x141a67838: mov qword ptr [rbp - 0x298], rcx
    *(uint8_t*)0x7fff001feb9f = t487;
    *(uint8_t*)0x7fff001feb9e = t488;
    *(uint8_t*)0x7fff001feb9d = t489;
    *(uint8_t*)0x7fff001feb9c = t490;
    *(uint8_t*)0x7fff001feb9b = t491;
    *(uint8_t*)0x7fff001feb9a = t492;
    *(uint8_t*)0x7fff001feb99 = t493;
    *(uint64_t*)0x7fff001feb98 = v4521;

    // 0x141a67846: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t494;
    *(uint8_t*)0x7fff001fedae = t495;
    *(uint8_t*)0x7fff001fedad = t496;
    *(uint8_t*)0x7fff001fedac = t497;
    *(uint8_t*)0x7fff001fedab = t498;
    *(uint8_t*)0x7fff001fedaa = t499;
    *(uint8_t*)0x7fff001feda9 = t500;
    *(uint64_t*)0x7fff001feda8 = v4534;

    // 0x141a67854: mov qword ptr [rbp - 0x210], rcx
    *(uint8_t*)0x7fff001fec27 = t501;
    *(uint8_t*)0x7fff001fec26 = t502;
    *(uint8_t*)0x7fff001fec25 = t503;
    *(uint8_t*)0x7fff001fec24 = t504;
    *(uint8_t*)0x7fff001fec23 = t505;
    *(uint8_t*)0x7fff001fec22 = t506;
    *(uint8_t*)0x7fff001fec21 = t507;
    *(uint64_t*)0x7fff001fec20 = v4547;

    // 0x141a67862: mov qword ptr [rbp - 0xb8], r15
    *(uint64_t*)0x7fff001fed78 = v2889;

    // 0x141a6786d: mov dword ptr [rcx + rax], r15d
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x141a67875: mov qword ptr [r12 + rdx], r15
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint64_t*)0x0 = v2889;

    // 0x141a678b2: mov qword ptr [rbp - 0x1e0], rax
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v4656;

    // 0x141a6794c: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v4821;

    // 0x141a679c1: mov qword ptr [rbp - 0x128], rdi
    *(uint64_t*)0x7fff001fed08 = v4948;

    // 0x141a679d8: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v4973;

    // 0x141a67a41: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v5100;

    // 0x141a67a55: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v5125;

    // 0x141a67abe: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v5252;

    // 0x141a67ad2: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v5277;

    // 0x141a67b31: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v4930;

    // 0x141a67b9f: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v5514;

    // 0x141a67bdd: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = 0xea;
    *(uint8_t*)0x7fff001fed76 = 0x7c;
    *(uint8_t*)0x7fff001fed75 = 0xe;
    *(uint8_t*)0x7fff001fed74 = 0x19;
    *(uint8_t*)0x7fff001fed73 = 0xf8;
    *(uint8_t*)0x7fff001fed72 = 0xc2;
    *(uint8_t*)0x7fff001fed71 = 0xba;
    *(uint64_t*)0x7fff001fed70 = v2805;

    // 0x141a67c08: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x83;
    *(uint8_t*)0x7fff001fed66 = 0xd4;
    *(uint8_t*)0x7fff001fed65 = 0x6c;
    *(uint8_t*)0x7fff001fed64 = 0xf4;
    *(uint64_t*)0x7fff001fed60 = v5632;

    // 0x141a67c1c: mov qword ptr [rbp - 0x130], r10
    *(uint64_t*)0x7fff001fed00 = v5462;

    // 0x141a67c39: mov qword ptr [rbp - 0x138], r15
    *(uint64_t*)0x7fff001fecf8 = v5482;

    // 0x141a67c69: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v5755;

    // 0x141a67c79: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v5789;

    // 0x141a67c7d: add qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint64_t*)0x7fff001fedb0 = 0x7fff001fed38;

    // 0x141a67c89: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v5823;

    // 0x141a67c90: mov qword ptr [rbp - 0x188], r9
    *(uint64_t*)0x7fff001feca8 = v5838;

    // 0x141a67c9b: mov qword ptr [rbp - 0x1d8], r11
    *(uint64_t*)0x7fff001fec58 = v5857;

    // 0x141a67cb7: mov qword ptr [rbp - 0x38], r12
    *(uint64_t*)0x7fff001fedf8 = v5890;

    // 0x141a67cc2: mov qword ptr [rbp - 0x180], rdi
    *(uint64_t*)0x7fff001fecb0 = v5911;

    // 0x141a67ccd: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v5926;

    // 0x141a67ce4: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v5945;

    // 0x141a67cf9: cmp rcx, rdi
    *(bytes<0>*)<sym> = v5965;

    // 0x141a67d01: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v5976;

    // 0x141a67d76: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6135;

    // 0x141a67d88: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v6154;

    // 0x141a67da4: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v6197;

    // 0x141a67db5: mov qword ptr [rbp - 0x120], rdx
    *(uint64_t*)0x7fff001fed10 = v6214;

    // 0x141a67dc4: cmp rcx, 0xc
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a67e08: mov qword ptr [rbp - 0x348], rcx
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x0;
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x0;
    *(uint8_t*)0x7fff001feae9 = 0x0;
    *(uint64_t*)0x7fff001feae8 = v6316;

    // 0x141a67e24: mov qword ptr [rbp - 0x190], r12
    *(uint64_t*)0x7fff001feca0 = v6355;

    // 0x141a67e32: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v6382;

    // 0x141a67e41: mov qword ptr [rbp - 0x128], r10
    *(uint64_t*)0x7fff001fed08 = v6336;

    // 0x141a67e87: mov qword ptr [rbp - 0x1f8], rsi
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v6500;

    // 0x141a67e9a: mov qword ptr [rbp - 0x268], rsi
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v6522;

    // 0x141a67ebc: mov dword ptr [rbp - 0xf0], esi
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x141a67ec8: cmp dx, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a67ee2: cmp ax, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a67ef5: cmp r11w, ax
    *(bytes<0>*)<sym> = 0x1417;

    // 0x141a67f10: cmp cx, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a67f3d: mov qword ptr [rbp - 0x310], rdi
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x0;
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0x0;
    *(uint8_t*)0x7fff001feb21 = 0x0;
    *(uint64_t*)0x7fff001feb20 = v6784;

    // 0x141a67f52: mov qword ptr [rbp - 0x318], r11
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x0;
    *(uint8_t*)0x7fff001feb1c = 0x0;
    *(uint8_t*)0x7fff001feb1b = 0x0;
    *(uint8_t*)0x7fff001feb1a = 0x0;
    *(uint8_t*)0x7fff001feb19 = 0x0;
    *(uint64_t*)0x7fff001feb18 = v6806;

    // 0x141a67f5c: mov dword ptr [rbp - 0x244], ecx
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint32_t*)0x7fff001febec = 0x0;

    // 0x141a67f65: mov dword ptr [rbp - 0x248], eax
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint8_t*)0x7fff001febe8 = 0x0;
    *(uint32_t*)0x7fff001febe8 = 0x0;

    // 0x141a67f73: mov dword ptr [rbp - 0x240], eax
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint8_t*)0x7fff001febf0 = 0x0;
    *(uint32_t*)0x7fff001febf0 = 0x0;

    // 0x141a67f91: cmp word ptr [rbp - 0x28], r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a67fa4: test r11d, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a67fbb: cmp dx, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a67fc8: test r9d, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a67ff3: test esi, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a68002: cmp r8w, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a6800e: cmp si, dx
    *(bytes<0>*)<sym> = 0x1a32;

    // 0x141a6805b: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a6806f: cmp si, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a6809b: cmp edi, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a680a2: test r10d, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a680bb: test edx, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a680c6: cmp r8w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a6815a: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v7564;

    // 0x141a68179: cmp rax, qword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = v7593;

    // 0x141a681be: mov qword ptr [rbp - 0x1d0], rsi
    *(uint8_t*)0x7fff001fec67 = 0xea;
    *(uint8_t*)0x7fff001fec66 = 0x80;
    *(uint8_t*)0x7fff001fec65 = 0x18;
    *(uint8_t*)0x7fff001fec64 = 0x4f;
    *(uint64_t*)0x7fff001fec60 = v7675;

    // 0x141a681d0: mov ecx, eax
    *(bytes<0>*)<sym> = t508;

    // 0x141a681dd: lea esi, [r9 + rcx]
    *(bytes<0>*)<sym> = t509;

    // 0x141a681ec: mov qword ptr [rbp - 0x108], rdi
    *(uint64_t*)0x7fff001fed28 = v7748;

    // 0x141a68200: mov eax, ecx
    *(bytes<0>*)<sym> = t509;

    // 0x141a68205: and eax, edx
    *(bytes<0>*)<sym> = t510;

    // 0x141a68207: and ebx, edx
    *(bytes<0>*)<sym> = t511;

    // 0x141a68210: and edx, ecx
    *(bytes<0>*)<sym> = t512;

    // 0x141a68217: add edx, edx
    *(bytes<0>*)<sym> = t513;

    // 0x141a68219: neg edx
    *(bytes<0>*)<sym> = t514;

    // 0x141a6821b: lea r14d, [rsi + rdx]
    *(bytes<0>*)<sym> = t515;

    // 0x141a6821f: add r14d, 0x940
    *(bytes<0>*)<sym> = t516;

    // 0x141a68226: lea r13d, [rsi + rcx]
    *(bytes<0>*)<sym> = t517;

    // 0x141a68232: and r10d, edx
    *(bytes<0>*)<sym> = t511;

    // 0x141a68235: and r13d, edx
    *(bytes<0>*)<sym> = t518;

    // 0x141a68238: and r14d, edx
    *(bytes<0>*)<sym> = t519;

    // 0x141a68241: mov qword ptr [rbp - 0x190], r9
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v7407;

    // 0x141a6824e: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v7892;

    // 0x141a68257: mov dword ptr [rbp - 0x23c], edx
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint32_t*)0x7fff001febf4 = 0x0;

    // 0x141a68260: mov qword ptr [rbp - 0x270], rdi
    *(uint8_t*)0x7fff001febc7 = t520;
    *(uint8_t*)0x7fff001febc6 = t521;
    *(uint8_t*)0x7fff001febc5 = t522;
    *(uint8_t*)0x7fff001febc4 = t523;
    *(uint8_t*)0x7fff001febc3 = t524;
    *(uint8_t*)0x7fff001febc2 = t525;
    *(uint8_t*)0x7fff001febc1 = t526;
    *(uint64_t*)0x7fff001febc0 = v7784;

    // 0x141a68267: mov r11d, ecx
    *(bytes<0>*)<sym> = t527;

    // 0x141a6826a: shr r11d, 0xd
    *(bytes<0>*)<sym> = t528;

    // 0x141a68272: and r11d, r15d
    *(bytes<0>*)<sym> = t529;

    // 0x141a6827e: mov r9d, ecx
    *(bytes<0>*)<sym> = t527;

    // 0x141a68281: shr r9d, 0xc
    *(bytes<0>*)<sym> = t530;

    // 0x141a6828b: cmp ax, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a68298: and r12d, r15d
    *(bytes<0>*)<sym> = t529;

    // 0x141a682a5: cmp r13d, eax
    *(bytes<0>*)<sym> = t531;

    // 0x141a682ae: cmp r10w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a682ba: and r10d, r15d
    *(bytes<0>*)<sym> = t529;

    // 0x141a682bd: lea ecx, [rdi + rsi]
    *(bytes<0>*)<sym> = t532;

    // 0x141a682c0: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t533;
    *(uint8_t*)0x7fff001fede6 = t534;
    *(uint8_t*)0x7fff001fede5 = t535;
    *(uint8_t*)0x7fff001fede4 = t536;
    *(uint8_t*)0x7fff001fede3 = t537;
    *(uint8_t*)0x7fff001fede2 = t538;
    *(uint8_t*)0x7fff001fede1 = t539;
    *(uint64_t*)0x7fff001fede0 = v8092;

    // 0x141a682c4: add edi, edi
    *(bytes<0>*)<sym> = t540;

    // 0x141a682c6: and edi, 0x97c
    *(bytes<0>*)<sym> = t541;

    // 0x141a682ce: cmp r14w, r13w
    *(bytes<0>*)<sym> = t542;

    // 0x141a682da: add eax, ecx
    *(bytes<0>*)<sym> = t543;

    // 0x141a682de: sub eax, ebx
    *(bytes<0>*)<sym> = t544;

    // 0x141a682e0: sub eax, edi
    *(bytes<0>*)<sym> = t545;

    // 0x141a682e5: shl eax, 0xd
    *(bytes<0>*)<sym> = t546;

    // 0x141a682e8: or eax, r14d
    *(bytes<0>*)<sym> = t547;

    // 0x141a682eb: mov dword ptr [rbp - 0x18], eax
    *(uint8_t*)0x7fff001fee1b = t548;
    *(uint8_t*)0x7fff001fee1a = t549;
    *(uint8_t*)0x7fff001fee19 = t550;
    *(uint32_t*)0x7fff001fee18 = v8180;

    // 0x141a682ee: and ecx, r15d
    *(bytes<0>*)<sym> = t551;

    // 0x141a682f1: mov dword ptr [rbp - 0xc8], ecx
    *(uint8_t*)0x7fff001fed6b = t552;
    *(uint8_t*)0x7fff001fed6a = t553;
    *(uint8_t*)0x7fff001fed69 = t554;
    *(uint32_t*)0x7fff001fed68 = v8195;

    // 0x141a682f7: and r13d, r15d
    *(bytes<0>*)<sym> = t555;

    // 0x141a68306: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v8222;

    // 0x141a68311: mov r14d, r15d
    *(bytes<0>*)<sym> = t556;

    // 0x141a68314: shr r14d, 0x1a
    *(bytes<0>*)<sym> = t557;

    // 0x141a6831b: mov dword ptr [rbp - 0x1c4], ecx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint32_t*)0x7fff001fec6c = 0x0;

    // 0x141a68321: mov eax, r15d
    *(bytes<0>*)<sym> = t556;

    // 0x141a68324: shr eax, 0x19
    *(bytes<0>*)<sym> = t558;

    // 0x141a68329: cmp r11w, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a68338: test r15d, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a68349: cmp r10w, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a68356: test r9d, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a6837d: cmp edx, eax
    *(bytes<0>*)<sym> = t559;

    // 0x141a68382: test dword ptr [rbp - 0x50], 0x1fff
    *(bytes<0>*)<sym> = t560;

    // 0x141a6838c: shr r10d, 0xc
    *(bytes<0>*)<sym> = t561;

    // 0x141a68390: lea r8d, [r14 + r14]
    *(bytes<0>*)<sym> = t562;

    // 0x141a683a1: cmp r13w, dx
    *(bytes<0>*)<sym> = t563;

    // 0x141a683a8: or edi, ebx
    *(bytes<0>*)<sym> = t564;

    // 0x141a683aa: neg edi
    *(bytes<0>*)<sym> = t565;

    // 0x141a683ac: test edi, 0x1fff
    *(bytes<0>*)<sym> = t566;

    // 0x141a683c6: movzx eax, sil
    *(bytes<0>*)<sym> = t567;
    *(bytes<0>*)<sym> = t568;

    // 0x141a683ca: shl eax, 0x1a
    *(bytes<0>*)<sym> = t569;

    // 0x141a683d5: and edx, ecx
    *(bytes<0>*)<sym> = t570;

    // 0x141a683d7: or edx, eax
    *(bytes<0>*)<sym> = t571;

    // 0x141a683d9: mov dword ptr [rbp - 0x18], edx
    *(uint8_t*)0x7fff001fee1b = t572;
    *(uint8_t*)0x7fff001fee1a = t573;
    *(uint8_t*)0x7fff001fee19 = t574;
    *(uint32_t*)0x7fff001fee18 = v8571;

    // 0x141a68406: mov qword ptr [rbp - 0x320], rdx
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x0;
    *(uint8_t*)0x7fff001feb14 = 0x0;
    *(uint8_t*)0x7fff001feb13 = 0x0;
    *(uint8_t*)0x7fff001feb12 = 0x0;
    *(uint8_t*)0x7fff001feb11 = 0x0;
    *(uint64_t*)0x7fff001feb10 = v8624;

    // 0x141a6846b: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v8757;

    // 0x141a6847a: mov dword ptr [rbp - 0x1c0], eax
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint8_t*)0x7fff001fec70 = 0x0;
    *(uint32_t*)0x7fff001fec70 = 0x0;

    // 0x141a68495: cmp r9w, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a684bd: cmp r10d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a684c6: cmp r11w, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a684e2: mov dword ptr [rbp - 0x1a8], edx
    *(uint32_t*)0x7fff001fec88 = 0x0;

    // 0x141a684f0: mov dword ptr [rbp - 0xc8], eax
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x141a684f9: cmp cx, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a68520: mov qword ptr [rbp - 0x258], r13
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v8795;

    // 0x141a6852f: mov qword ptr [rbp - 0x260], rax
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v9036;

    // 0x141a6853b: mov dword ptr [rbp - 0x238], edx
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint8_t*)0x7fff001febf8 = 0x0;
    *(uint32_t*)0x7fff001febf8 = 0x0;

    // 0x141a68566: cmp word ptr [rbp - 0x1c0], r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a68579: test r8d, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a68592: cmp r11d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a68598: test r12d, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a685a8: cmp word ptr [rbp - 0x1a8], r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a685b7: test ebx, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a685de: cmp r13w, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a68609: sub r10d, eax
    *(bytes<0>*)<sym> = t575;

    // 0x141a68614: add r10d, eax
    *(bytes<0>*)<sym> = t576;

    // 0x141a68617: mov dword ptr [rbp - 0x158], r10d
    *(uint8_t*)0x7fff001fecdb = t577;
    *(uint8_t*)0x7fff001fecda = t578;
    *(uint8_t*)0x7fff001fecd9 = t579;
    *(uint32_t*)0x7fff001fecd8 = v9376;

    // 0x141a6866a: mov qword ptr [rbp - 0x160], rcx
    *(uint64_t*)0x7fff001fecd0 = v9451;

    // 0x141a68689: cmp rax, 0x14
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a686e0: mov qword ptr [rbp - 0x168], rdi
    *(uint64_t*)0x7fff001fecc8 = v9598;

    // 0x141a6872d: mov qword ptr [rbp - 0x1f0], rdx
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v9509;

    // 0x141a6873c: mov qword ptr [rbp - 0x1e8], rdx
    *(uint64_t*)0x7fff001fec48 = v9717;

    // 0x141a68745: mov dword ptr [rbp - 0x1bc], ecx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint32_t*)0x7fff001fec74 = 0x0;

    // 0x141a68754: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v9755;

    // 0x141a68776: cmp r11w, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a68792: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a6879b: cmp di, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a687b9: mov dword ptr [rbp - 0x40], edi
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x141a687bf: cmp r13w, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a687cb: mov qword ptr [rbp - 0xe8], r9
    *(uint64_t*)0x7fff001fed48 = v9959;

    // 0x141a6880e: mov qword ptr [rbp - 0x250], r9
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v10048;

    // 0x141a68823: mov qword ptr [rbp - 0x1a8], r10
    *(uint64_t*)0x7fff001fec88 = v10070;

    // 0x141a68831: mov dword ptr [rbp - 0x234], r9d
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint32_t*)0x7fff001febfc = 0x0;

    // 0x141a68847: cmp word ptr [rbp - 0x1bc], r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a6885c: test r9d, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a6886c: cmp r15w, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a68877: test esi, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a688a5: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a688ab: test dword ptr [rbp - 0xe8], 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a688cc: cmp word ptr [rbp - 0x178], r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a688fb: mov qword ptr [r9 + r8], rcx
    *(uint64_t*)0x7fff001fed38 = v10331;

    // 0x141a68960: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a68973: cmp r9w, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a6899d: cmp r10d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a689a4: test edx, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a689b2: cmp r11w, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a689cc: mov dword ptr [rbp - 0x180], edx
    *(uint32_t*)0x7fff001fecb0 = 0xe9fc9be6;

    // 0x141a689d9: test ebx, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a68a57: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v10828;

    // 0x141a68a76: cmp rax, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a68ad0: mov qword ptr [rbp - 0xb0], rdi
    *(uint64_t*)0x7fff001fed80 = v10982;

    // 0x141a68b22: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v11105;

    // 0x141a68b2a: mov dword ptr [rbp - 0x110], esi
    *(uint32_t*)0x7fff001fed20 = 0x0;

    // 0x141a68b36: mov qword ptr [rbp - 0x1d8], r8
    *(uint8_t*)0x7fff001fec5f = 0xcb;
    *(uint8_t*)0x7fff001fec5e = 0x76;
    *(uint8_t*)0x7fff001fec5d = 0x5;
    *(uint8_t*)0x7fff001fec5c = 0x94;
    *(uint8_t*)0x7fff001fec5b = 0x1a;
    *(uint8_t*)0x7fff001fec5a = 0x43;
    *(uint8_t*)0x7fff001fec59 = 0xb2;
    *(uint64_t*)0x7fff001fec58 = v11017;

    // 0x141a68b60: cmp cx, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a68b74: cmp r14w, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a68b88: cmp r10w, r14w
    *(bytes<0>*)<sym> = 0x35d;

    // 0x141a68b9d: cmp di, r10w
    *(bytes<0>*)<sym> = 0xfb4e;

    // 0x141a68bc1: mov qword ptr [rbp - 0x188], r13
    *(uint64_t*)0x7fff001feca8 = v10327;

    // 0x141a68bcd: mov qword ptr [rbp - 0x178], rcx
    *(uint64_t*)0x7fff001fecb8 = v11397;

    // 0x141a68be9: mov dword ptr [rbp - 0x1d0], ecx
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint32_t*)0x7fff001fec60 = 0x0;

    // 0x141a68c07: cmp r9w, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a68c38: test r9d, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a68c52: cmp dx, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a68c60: test r8d, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a68c86: test esi, 0x1fff
    *(bytes<0>*)<sym> = 0x1ffe;

    // 0x141a68c93: cmp r15w, r10w
    *(bytes<0>*)<sym> = 0xfffe;

    // 0x141a68ca1: cmp r10w, dx
    *(bytes<0>*)<sym> = 0xf5e3;

    // 0x141a68d06: mov eax, eax
    *(bytes<0>*)<sym> = t580;

    // 0x141a68d1a: mov qword ptr [rbp - 0x308], rdx
    *(uint8_t*)0x7fff001feb2f = 0x0;
    *(uint8_t*)0x7fff001feb2e = 0x0;
    *(uint8_t*)0x7fff001feb2d = 0x0;
    *(uint8_t*)0x7fff001feb2c = 0x0;
    *(uint8_t*)0x7fff001feb2b = 0x0;
    *(uint8_t*)0x7fff001feb2a = 0x0;
    *(uint8_t*)0x7fff001feb29 = 0x0;
    *(uint64_t*)0x7fff001feb28 = v11816;

    // 0x141a68d21: add eax, esi
    *(bytes<0>*)<sym> = t581;

    // 0x141a68d2c: mov edx, r10d
    *(bytes<0>*)<sym> = t582;

    // 0x141a68d34: and edx, esi
    *(bytes<0>*)<sym> = t583;

    // 0x141a68d36: mov dword ptr [rbp - 0x140], edx
    *(uint8_t*)0x7fff001fecf3 = t584;
    *(uint8_t*)0x7fff001fecf2 = t585;
    *(uint8_t*)0x7fff001fecf1 = t586;
    *(uint32_t*)0x7fff001fecf0 = v11868;

    // 0x141a68d3c: and ecx, esi
    *(bytes<0>*)<sym> = t587;

    // 0x141a68d46: and edx, r8d
    *(bytes<0>*)<sym> = t588;

    // 0x141a68d49: add edx, edx
    *(bytes<0>*)<sym> = t589;

    // 0x141a68d4b: neg edx
    *(bytes<0>*)<sym> = t590;

    // 0x141a68d4d: lea esi, [rax + rdx]
    *(bytes<0>*)<sym> = t591;

    // 0x141a68d50: add esi, 0x536
    *(bytes<0>*)<sym> = t592;

    // 0x141a68d56: lea edi, [rax + r8]
    *(bytes<0>*)<sym> = t593;

    // 0x141a68d62: and r9d, edx
    *(bytes<0>*)<sym> = t587;

    // 0x141a68d65: and edi, edx
    *(bytes<0>*)<sym> = t594;

    // 0x141a68d67: and esi, edx
    *(bytes<0>*)<sym> = t595;

    // 0x141a68d69: mov r11d, r10d
    *(bytes<0>*)<sym> = t582;

    // 0x141a68d6c: shr r11d, 0xd
    *(bytes<0>*)<sym> = t596;

    // 0x141a68d73: and eax, edx
    *(bytes<0>*)<sym> = t597;

    // 0x141a68d7b: mov dword ptr [rbp - 0x22c], eax
    *(uint8_t*)0x7fff001fec07 = t598;
    *(uint8_t*)0x7fff001fec06 = t599;
    *(uint8_t*)0x7fff001fec05 = t600;
    *(uint8_t*)0x7fff001fec04 = t601;
    *(uint32_t*)0x7fff001fec04 = v11977;

    // 0x141a68d81: mov eax, r10d
    *(bytes<0>*)<sym> = t582;

    // 0x141a68d87: shr eax, 0xc
    *(bytes<0>*)<sym> = t602;

    // 0x141a68d8a: mov dword ptr [rbp - 0x144], eax
    *(uint8_t*)0x7fff001fecef = t603;
    *(uint8_t*)0x7fff001fecee = t604;
    *(uint8_t*)0x7fff001feced = t605;
    *(uint8_t*)0x7fff001fecec = t606;
    *(uint32_t*)0x7fff001fecec = v11999;

    // 0x141a68d9f: cmp word ptr [rbp - 0xe8], cx
    *(bytes<0>*)<sym> = t607;

    // 0x141a68db0: mov qword ptr [rbp - 0x2c0], r11
    *(uint8_t*)0x7fff001feb77 = t608;
    *(uint8_t*)0x7fff001feb76 = t609;
    *(uint8_t*)0x7fff001feb75 = t610;
    *(uint8_t*)0x7fff001feb74 = t611;
    *(uint8_t*)0x7fff001feb73 = t612;
    *(uint8_t*)0x7fff001feb72 = t613;
    *(uint8_t*)0x7fff001feb71 = t614;
    *(uint64_t*)0x7fff001feb70 = v11968;

    // 0x141a68db7: add eax, edx
    *(bytes<0>*)<sym> = t615;

    // 0x141a68dbc: and r10d, r13d
    *(bytes<0>*)<sym> = t616;

    // 0x141a68dbf: mov dword ptr [rbp - 0x98], r10d
    *(uint8_t*)0x7fff001fed9b = t617;
    *(uint8_t*)0x7fff001fed9a = t618;
    *(uint8_t*)0x7fff001fed99 = t619;
    *(uint32_t*)0x7fff001fed98 = v12081;

    // 0x141a68dcb: cmp edi, r8d
    *(bytes<0>*)<sym> = t620;

    // 0x141a68dd5: cmp r9w, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a68df6: mov dword ptr [r9 + rcx], r14d
    *(uint8_t*)0x7fff001fed3b = t577;
    *(uint8_t*)0x7fff001fed3a = t578;
    *(uint8_t*)0x7fff001fed39 = t579;
    *(uint32_t*)0x7fff001fed38 = v9376;

    // 0x141a68dff: and ecx, r13d
    *(bytes<0>*)<sym> = t616;

    // 0x141a68e02: mov dword ptr [rbp - 0x120], ecx
    *(uint8_t*)0x7fff001fed13 = t621;
    *(uint8_t*)0x7fff001fed12 = t622;
    *(uint8_t*)0x7fff001fed11 = t623;
    *(uint32_t*)0x7fff001fed10 = v12163;

    // 0x141a68e08: lea r15d, [rax + r10]
    *(bytes<0>*)<sym> = t624;

    // 0x141a68e0c: add eax, eax
    *(bytes<0>*)<sym> = t625;

    // 0x141a68e0e: and eax, 0x60c
    *(bytes<0>*)<sym> = t626;

    // 0x141a68e16: cmp si, di
    *(bytes<0>*)<sym> = t627;

    // 0x141a68e22: add ecx, r15d
    *(bytes<0>*)<sym> = t628;

    // 0x141a68e28: sub ecx, r9d
    *(bytes<0>*)<sym> = t629;

    // 0x141a68e2b: sub ecx, eax
    *(bytes<0>*)<sym> = t630;

    // 0x141a68e2f: shl ecx, 0xd
    *(bytes<0>*)<sym> = t631;

    // 0x141a68e32: or ecx, esi
    *(bytes<0>*)<sym> = t632;

    // 0x141a68e37: mov qword ptr [rbp - 0x180], r12
    *(uint8_t*)0x7fff001fecb7 = t633;
    *(uint8_t*)0x7fff001fecb6 = t634;
    *(uint8_t*)0x7fff001fecb5 = t635;
    *(uint8_t*)0x7fff001fecb4 = t636;
    *(uint8_t*)0x7fff001fecb3 = t637;
    *(uint8_t*)0x7fff001fecb2 = t638;
    *(uint8_t*)0x7fff001fecb1 = t639;
    *(uint64_t*)0x7fff001fecb0 = v11997;

    // 0x141a68e3e: mov edi, esi
    *(bytes<0>*)<sym> = t640;

    // 0x141a68e40: shr edi, 0x1a
    *(bytes<0>*)<sym> = t641;

    // 0x141a68e46: mov qword ptr [rbp - 0x2c8], rdi
    *(uint8_t*)0x7fff001feb6f = t642;
    *(uint8_t*)0x7fff001feb6e = t643;
    *(uint8_t*)0x7fff001feb6d = t644;
    *(uint8_t*)0x7fff001feb6c = t645;
    *(uint8_t*)0x7fff001feb6b = t646;
    *(uint8_t*)0x7fff001feb6a = t647;
    *(uint8_t*)0x7fff001feb69 = t648;
    *(uint64_t*)0x7fff001feb68 = v12281;

    // 0x141a68e4d: mov edi, esi
    *(bytes<0>*)<sym> = t640;

    // 0x141a68e4f: shr edi, 0x19
    *(bytes<0>*)<sym> = t649;

    // 0x141a68e52: mov dword ptr [rbp - 0x230], edi
    *(uint8_t*)0x7fff001fec03 = t650;
    *(uint8_t*)0x7fff001fec02 = t651;
    *(uint8_t*)0x7fff001fec01 = t652;
    *(uint8_t*)0x7fff001fec00 = t653;
    *(uint32_t*)0x7fff001fec00 = v12304;

    // 0x141a68e6e: and r14d, r13d
    *(bytes<0>*)<sym> = t654;

    // 0x141a68e71: and ebx, r13d
    *(bytes<0>*)<sym> = t655;

    // 0x141a68e74: mov dword ptr [rbp - 0x118], ebx
    *(uint8_t*)0x7fff001fed1b = t656;
    *(uint8_t*)0x7fff001fed1a = t657;
    *(uint8_t*)0x7fff001fed19 = t658;
    *(uint32_t*)0x7fff001fed18 = v12354;

    // 0x141a68e81: cmp word ptr [rbp - 0x110], r12w
    *(bytes<0>*)<sym> = t659;

    // 0x141a68e8d: lea r13d, [rdx + r11]
    *(bytes<0>*)<sym> = t660;

    // 0x141a68e91: test r13d, 0x1fff
    *(bytes<0>*)<sym> = t661;

    // 0x141a68ea5: test r15d, 0x1fff
    *(bytes<0>*)<sym> = t662;

    // 0x141a68eb8: cmp r14d, esi
    *(bytes<0>*)<sym> = t663;

    // 0x141a68ec2: cmp word ptr [rbp - 0x120], r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a68ed6: test ebx, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a68ee8: lea edi, [rdx + rdx]
    *(bytes<0>*)<sym> = t664;

    // 0x141a68eef: mov ebx, r9d
    *(bytes<0>*)<sym> = t665;

    // 0x141a68efb: cmp word ptr [rbp - 0x118], r14w
    *(bytes<0>*)<sym> = t666;

    // 0x141a68f32: movzx eax, dl
    *(bytes<0>*)<sym> = t667;
    *(bytes<0>*)<sym> = t668;

    // 0x141a68f35: shl eax, 0x1a
    *(bytes<0>*)<sym> = t669;

    // 0x141a68f3d: and ecx, edx
    *(bytes<0>*)<sym> = t670;

    // 0x141a68f3f: or ecx, eax
    *(bytes<0>*)<sym> = t671;

    // 0x141a68f44: sub ecx, eax
    *(bytes<0>*)<sym> = t672;

    // 0x141a68f4a: add ecx, eax
    *(bytes<0>*)<sym> = t673;

    // 0x141a68f5d: mov dword ptr [rdx + rax], ecx
    *(uint8_t*)0x7fff001fed3b = t674;
    *(uint8_t*)0x7fff001fed3a = t675;
    *(uint8_t*)0x7fff001fed39 = t676;
    *(uint32_t*)0x7fff001fed38 = v12648;

    // 0x141a68f7f: cmp rcx, 0x50
    *(bytes<0>*)<sym> = t677;

    // 0x141a68f83: adc eax, 0
    *(bytes<0>*)<sym> = t678;

    // 0x141a68fd4: mov qword ptr [rbp - 0x158], r9
    *(uint8_t*)0x7fff001fecdf = t679;
    *(uint8_t*)0x7fff001fecde = t680;
    *(uint8_t*)0x7fff001fecdd = t681;
    *(uint8_t*)0x7fff001fecdc = t682;
    *(uint8_t*)0x7fff001fecdb = t683;
    *(uint8_t*)0x7fff001fecda = t684;
    *(uint8_t*)0x7fff001fecd9 = t685;
    *(uint64_t*)0x7fff001fecd8 = v12806;

    // 0x141a69055: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = t686;
    *(uint8_t*)0x7fff001fedae = t687;
    *(uint8_t*)0x7fff001fedad = t688;
    *(uint8_t*)0x7fff001fedac = t689;
    *(uint8_t*)0x7fff001fedab = t690;
    *(uint8_t*)0x7fff001fedaa = t691;
    *(uint8_t*)0x7fff001feda9 = t692;
    *(uint64_t*)0x7fff001feda8 = v12933;

    // 0x141a69061: mov qword ptr [rbp - 0x2e0], rsi
    *(uint8_t*)0x7fff001feb57 = 0x2c;
    *(uint8_t*)0x7fff001feb56 = 0x7f;
    *(uint8_t*)0x7fff001feb55 = 0x96;
    *(uint8_t*)0x7fff001feb54 = 0x4d;
    *(uint8_t*)0x7fff001feb53 = 0x78;
    *(uint8_t*)0x7fff001feb52 = 0xa0;
    *(uint8_t*)0x7fff001feb51 = 0x7b;
    *(uint64_t*)0x7fff001feb50 = v12952;

    // 0x141a69079: cmp rcx, 0x1c
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a690cc: mov qword ptr [rbp - 0x300], rbx
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x0;
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x0;
    *(uint8_t*)0x7fff001feb31 = 0x0;
    *(uint64_t*)0x7fff001feb30 = v13076;

    // 0x141a690de: mov qword ptr [rbp - 0x2e8], r13
    *(uint8_t*)0x7fff001feb4f = 0xd3;
    *(uint8_t*)0x7fff001feb4e = 0x80;
    *(uint8_t*)0x7fff001feb4d = 0x69;
    *(uint8_t*)0x7fff001feb4c = 0xb2;
    *(uint8_t*)0x7fff001feb4b = 0x87;
    *(uint8_t*)0x7fff001feb4a = 0x5f;
    *(uint8_t*)0x7fff001feb49 = 0x84;
    *(uint64_t*)0x7fff001feb48 = v13105;

    // 0x141a69110: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a69120: mov qword ptr [rbp - 0x2f8], rbx
    *(uint8_t*)0x7fff001feb3f = 0x54;
    *(uint8_t*)0x7fff001feb3e = 0xb6;
    *(uint8_t*)0x7fff001feb3d = 0xb8;
    *(uint8_t*)0x7fff001feb3c = 0x19;
    *(uint8_t*)0x7fff001feb3b = 0x27;
    *(uint8_t*)0x7fff001feb3a = 0xe1;
    *(uint8_t*)0x7fff001feb39 = 0x4;
    *(uint64_t*)0x7fff001feb38 = v13186;

    // 0x141a69175: mov qword ptr [rbp - 0x2d8], rax
    *(uint8_t*)0x7fff001feb5f = 0x4;
    *(uint8_t*)0x7fff001feb5e = 0xf8;
    *(uint8_t*)0x7fff001feb5d = 0x8e;
    *(uint8_t*)0x7fff001feb5c = 0x35;
    *(uint8_t*)0x7fff001feb5b = 0x80;
    *(uint8_t*)0x7fff001feb5a = 0xf8;
    *(uint8_t*)0x7fff001feb59 = 0x67;
    *(uint64_t*)0x7fff001feb58 = v13285;

    // 0x141a691b3: mov qword ptr [rbp - 0x120], rcx
    *(uint64_t*)0x7fff001fed10 = v13355;

    // 0x141a69205: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v13467;

    // 0x141a69217: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v13507;

    // 0x141a6922a: mov dword ptr [rbp - 0x10], ebx
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x141a6923c: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v13580;

    // 0x141a6927e: lea ecx, [rax + rsi]
    *(bytes<0>*)<sym> = t693;

    // 0x141a69296: and edx, 0x729
    *(bytes<0>*)<sym> = t694;

    // 0x141a6929c: add edx, edx
    *(bytes<0>*)<sym> = t695;

    // 0x141a692a3: add esi, 0x1729
    *(bytes<0>*)<sym> = t696;

    // 0x141a692ac: sub esi, edx
    *(bytes<0>*)<sym> = t697;

    // 0x141a692b7: mov dword ptr [rbp - 0x50], edx
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x141a692c6: mov qword ptr [rbp - 0x120], rax
    *(uint64_t*)0x7fff001fed10 = v13821;

    // 0x141a692de: mov dword ptr [rbp - 0x38], r11d
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x141a692ec: mov qword ptr [rbp - 0xa8], r11
    *(uint64_t*)0x7fff001fed88 = v13870;

    // 0x141a69302: mov qword ptr [rbp - 0xa0], r11
    *(uint64_t*)0x7fff001fed90 = v13899;

    // 0x141a69310: mov dword ptr [rbp - 0x70], r11d
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x141a69317: mov qword ptr [rbp - 0x100], r13
    *(uint64_t*)0x7fff001fed30 = v13933;

    // 0x141a69327: mov qword ptr [rbp - 0x2b8], r12
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint64_t*)0x7fff001feb78 = v13963;

    // 0x141a6932e: and ecx, eax
    *(bytes<0>*)<sym> = t698;

    // 0x141a69330: mov dword ptr [rbp - 0x168], ecx
    *(uint8_t*)0x7fff001feccb = t699;
    *(uint8_t*)0x7fff001fecca = t700;
    *(uint8_t*)0x7fff001fecc9 = t701;
    *(uint32_t*)0x7fff001fecc8 = v13981;

    // 0x141a69343: mov qword ptr [rbp - 0x170], r15
    *(uint64_t*)0x7fff001fecc0 = v14010;

    // 0x141a6934a: and r9d, eax
    *(bytes<0>*)<sym> = t698;

    // 0x141a6934d: mov qword ptr [rbp - 0x160], r9
    *(uint8_t*)0x7fff001fecd7 = t702;
    *(uint8_t*)0x7fff001fecd6 = t703;
    *(uint8_t*)0x7fff001fecd5 = t704;
    *(uint8_t*)0x7fff001fecd4 = t705;
    *(uint8_t*)0x7fff001fecd3 = t706;
    *(uint8_t*)0x7fff001fecd2 = t707;
    *(uint8_t*)0x7fff001fecd1 = t708;
    *(uint64_t*)0x7fff001fecd0 = v14029;

    // 0x141a69354: and r14d, eax
    *(bytes<0>*)<sym> = t709;

    // 0x141a69357: mov dword ptr [rbp - 0x21c], r14d
    *(uint8_t*)0x7fff001fec17 = t710;
    *(uint8_t*)0x7fff001fec16 = t711;
    *(uint8_t*)0x7fff001fec15 = t712;
    *(uint8_t*)0x7fff001fec14 = t713;
    *(uint32_t*)0x7fff001fec14 = v14047;

    // 0x141a6935e: and esi, eax
    *(bytes<0>*)<sym> = t714;

    // 0x141a69360: mov dword ptr [rbp - 0x220], esi
    *(uint8_t*)0x7fff001fec13 = t715;
    *(uint8_t*)0x7fff001fec12 = t716;
    *(uint8_t*)0x7fff001fec11 = t717;
    *(uint8_t*)0x7fff001fec10 = t718;
    *(uint32_t*)0x7fff001fec10 = v14062;

    // 0x141a6938f: mov qword ptr [rbp - 0x1e8], rsi
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v14079;

    // 0x141a6939a: cmp word ptr [rbp - 0x18], cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a693a1: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v14146;

    // 0x141a693b9: mov qword ptr [rbp - 0x110], rdx
    *(uint64_t*)0x7fff001fed20 = v14187;

    // 0x141a693c6: cmp word ptr [rbp - 4], r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a693ce: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v14223;

    // 0x141a693d4: cmp r8w, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a693e8: cmp r12w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a693f1: mov dword ptr [rbp - 4], edx
    *(uint32_t*)0x7fff001fee2c = 0x0;

    // 0x141a69401: mov qword ptr [rbp - 0x2d0], rsi
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint64_t*)0x7fff001feb60 = v14294;

    // 0x141a6941b: cmp r12w, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a6942f: cmp r8w, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a69437: mov dword ptr [rbp - 0x118], esi
    *(uint32_t*)0x7fff001fed18 = 0x0;

    // 0x141a6943f: cmp r8w, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a6944a: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v14400;

    // 0x141a69460: mov qword ptr [rbp - 0x2f0], r15
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint64_t*)0x7fff001feb40 = v14417;

    // 0x141a6947b: mov qword ptr [rbp - 0xf0], r10
    *(uint64_t*)0x7fff001fed40 = v14355;

    // 0x141a6949d: mov dword ptr [rbp - 0x218], esi
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint8_t*)0x7fff001fec18 = 0x0;
    *(uint32_t*)0x7fff001fec18 = 0x0;

    // 0x141a694a6: mov dword ptr [rbp - 0x228], r15d
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint8_t*)0x7fff001fec08 = 0x0;
    *(uint32_t*)0x7fff001fec08 = 0x0;

    // 0x141a694c5: cmp si, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a694cc: mov dword ptr [rbp - 0x158], ecx
    *(uint32_t*)0x7fff001fecd8 = 0x0;

    // 0x141a694d4: cmp si, word ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a694db: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v14587;

    // 0x141a69503: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v14315;

    // 0x141a69517: mov qword ptr [rbp - 0xe8], r12
    *(uint64_t*)0x7fff001fed48 = v14495;

    // 0x141a6952c: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v14701;

    // 0x141a6953a: mov dword ptr [rbp - 0x214], ebx
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint32_t*)0x7fff001fec1c = 0x0;

    // 0x141a69543: mov dword ptr [rbp - 0x224], r9d
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint32_t*)0x7fff001fec0c = 0x0;

    // 0x141a6955a: cmp word ptr [rbp - 0x14c], si
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a69573: cmp si, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a6957a: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v14807;

    // 0x141a695de: mov qword ptr [rbp - 0x2b0], r10
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint64_t*)0x7fff001feb80 = v14948;

    // 0x141a695ee: mov dword ptr [rbp - 0x13c], ecx
    *(uint32_t*)0x7fff001fecf4 = 0x0;

    // 0x141a695f6: mov dword ptr [rbp - 0x14c], ebx
    *(uint32_t*)0x7fff001fece4 = 0x0;

    // 0x141a6960a: cmp word ptr [rbp - 0x140], cx
    *(bytes<0>*)<sym> = t719;

    // 0x141a69614: mov dword ptr [rbp - 0xa8], eax
    *(uint32_t*)0x7fff001fed88 = t720;

    // 0x141a69622: cmp word ptr [rbp - 0x170], cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a6962c: mov dword ptr [rbp - 0x108], eax
    *(uint32_t*)0x7fff001fed28 = 0x0;

    // 0x141a696a0: mov dword ptr [rbp - 0xd4], eax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint32_t*)0x7fff001fed5c = 0x0;

    // 0x141a696a9: mov dword ptr [rbp - 0x148], r8d
    *(uint32_t*)0x7fff001fece8 = 0x0;

    // 0x141a696b4: mov dword ptr [rbp - 0x140], eax
    *(uint32_t*)0x7fff001fecf0 = 0x0;

    // 0x141a69725: add r11d, dword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = t721;

    // 0x141a69742: and ebx, r12d
    *(bytes<0>*)<sym> = t722;

    // 0x141a69745: mov dword ptr [rbp - 0x100], ebx
    *(uint8_t*)0x7fff001fed33 = t723;
    *(uint8_t*)0x7fff001fed32 = t724;
    *(uint8_t*)0x7fff001fed31 = t725;
    *(uint32_t*)0x7fff001fed30 = v15420;

    // 0x141a69754: cmp r12w, word ptr [rbp - 0x168]
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a6975f: mov dword ptr [rbp - 0x168], ebx
    *(uint32_t*)0x7fff001fecc8 = 0x0;

    // 0x141a697b6: mov qword ptr [rbp - 0x110], rdx
    *(uint64_t*)0x7fff001fed20 = v15602;

    // 0x141a697d1: mov dword ptr [rbp - 0x1a0], r9d
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint32_t*)0x7fff001fec90 = 0x0;

    // 0x141a697db: mov dword ptr [rbp - 0x98], r8d
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x141a697ee: mov dword ptr [rbp - 0xe0], edi
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x141a697fa: and eax, esi
    *(bytes<0>*)<sym> = t722;

    // 0x141a697fc: mov dword ptr [rbp - 0x150], eax
    *(uint8_t*)0x7fff001fece3 = t726;
    *(uint8_t*)0x7fff001fece2 = t727;
    *(uint8_t*)0x7fff001fece1 = t728;
    *(uint32_t*)0x7fff001fece0 = v15704;

    // 0x141a69815: cmp di, si
    *(bytes<0>*)<sym> = t729;

    // 0x141a69828: cmp bx, di
    *(bytes<0>*)<sym> = t730;

    // 0x141a6982e: mov dword ptr [rbp - 0x170], eax
    *(uint32_t*)0x7fff001fecc0 = t731;

    // 0x141a69834: shr esi, 0xc
    *(bytes<0>*)<sym> = t732;

    // 0x141a69837: lea edi, [rsi + r11*2]
    *(bytes<0>*)<sym> = t733;

    // 0x141a6983b: and edi, 0x1ad7
    *(bytes<0>*)<sym> = t734;

    // 0x141a69841: mov dword ptr [rbp - 0x160], edi
    *(uint8_t*)0x7fff001fecd3 = t735;
    *(uint8_t*)0x7fff001fecd2 = t736;
    *(uint8_t*)0x7fff001fecd1 = t737;
    *(uint32_t*)0x7fff001fecd0 = v15780;

    // 0x141a69847: add r8d, 0x1d6b
    *(bytes<0>*)<sym> = t738;

    // 0x141a69851: sub r8d, eax
    *(bytes<0>*)<sym> = t739;

    // 0x141a69854: sub r8d, edi
    *(bytes<0>*)<sym> = t740;

    // 0x141a6985a: shl r8d, 0xd
    *(bytes<0>*)<sym> = t741;

    // 0x141a6985e: or r8d, ebx
    *(bytes<0>*)<sym> = t742;

    // 0x141a69861: mov dword ptr [rbp - 0x144], r8d
    *(uint8_t*)0x7fff001fecef = t743;
    *(uint8_t*)0x7fff001fecee = t744;
    *(uint8_t*)0x7fff001feced = t745;
    *(uint8_t*)0x7fff001fecec = t746;
    *(uint32_t*)0x7fff001fecec = v15834;

    // 0x141a6988e: and esi, r15d
    *(bytes<0>*)<sym> = t747;

    // 0x141a69891: mov dword ptr [rbp - 0x178], esi
    *(uint8_t*)0x7fff001fecbb = t748;
    *(uint8_t*)0x7fff001fecba = t749;
    *(uint8_t*)0x7fff001fecb9 = t750;
    *(uint32_t*)0x7fff001fecb8 = v15880;

    // 0x141a69897: and edi, r15d
    *(bytes<0>*)<sym> = t751;

    // 0x141a6989a: mov dword ptr [rbp - 0xe8], edi
    *(uint8_t*)0x7fff001fed4b = t752;
    *(uint8_t*)0x7fff001fed4a = t753;
    *(uint8_t*)0x7fff001fed49 = t754;
    *(uint32_t*)0x7fff001fed48 = v15895;

    // 0x141a698be: mov qword ptr [rbp - 0x1a8], rsi
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v15939;

    // 0x141a698c5: cmp word ptr [rbp - 0x1bc], r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a698dc: test edi, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a698eb: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v15996;

    // 0x141a698f6: cmp word ptr [rbp - 0x23c], r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a6990f: test esi, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a6991f: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v16054;

    // 0x141a69927: cmp r11w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a6993d: test edi, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a69959: test edi, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a6996f: cmp r9w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a6997c: test dword ptr [rbp - 0x228], 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a69993: cmp r9w, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a699b1: mov dword ptr [rbp - 0x80], r12d
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x141a699ca: mov dword ptr [rbp - 0x18], ebx
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x141a699d9: test esi, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a699f5: cmp dx, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a69a07: cmp dx, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a69a0e: test dword ptr [rbp - 0x224], 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a69a5e: mov dword ptr [rbp - 0x1c], r9d
    *(uint32_t*)0x7fff001fee14 = 0x0;

    // 0x141a69a6c: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v16489;

    // 0x141a69a7f: test esi, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a69a91: cmp bx, word ptr [rbp - 0xd4]
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a69aa3: cmp bx, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a69aab: test dword ptr [rbp - 0x14c], 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a69ae0: mov dword ptr [rbp - 0xb0], r8d
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x141a69b1a: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v16724;

    // 0x141a69b27: cmp word ptr [rbp - 0x1c0], bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a69b3c: test ecx, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a69b4b: mov dword ptr [rbp - 0xd0], r8d
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x141a69b59: cmp r10w, word ptr [rbp - 0xd4]
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a69b65: test dword ptr [rbp - 0x148], 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a69bc8: mov qword ptr [rbp - 0x70], r12
    *(uint64_t*)0x7fff001fedc0 = v16970;

    // 0x141a69bd2: cmp word ptr [rbp - 0x22c], ax
    *(bytes<0>*)<sym> = t755;

    // 0x141a69bdc: mov esi, dword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = t720;

    // 0x141a69beb: test ecx, 0x1fff
    *(bytes<0>*)<sym> = t756;

    // 0x141a69bfa: mov dword ptr [rbp - 0xa8], esi
    *(uint32_t*)0x7fff001fed88 = t757;

    // 0x141a69c06: cmp word ptr [rbp - 0x90], ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a69c2e: mov qword ptr [rdx + rcx], rdi
    *(uint64_t*)0x7fff001fed38 = v17065;

    // 0x141a69c32: test dword ptr [rbp - 0x98], 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a69c94: mov dword ptr [rbp - 0xa0], r13d
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x141a69d26: cmp r13w, word ptr [rbp - 0x100]
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a69d32: test dword ptr [rbp - 0xe0], 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a69dab: mov esi, dword ptr [rbp - 0x170]
    *(bytes<0>*)<sym> = t731;

    // 0x141a69db7: add eax, esi
    *(bytes<0>*)<sym> = t758;

    // 0x141a69db9: neg eax
    *(bytes<0>*)<sym> = t759;

    // 0x141a69dbb: test eax, 0x1fff
    *(bytes<0>*)<sym> = t760;

    // 0x141a69dcc: cmp word ptr [rbp - 0xe8], di
    *(bytes<0>*)<sym> = t761;

    // 0x141a69de5: shr ecx, 0xc
    *(bytes<0>*)<sym> = t762;

    // 0x141a69de8: lea edx, [r12 + r12]
    *(bytes<0>*)<sym> = t763;

    // 0x141a69df3: cmp di, si
    *(bytes<0>*)<sym> = t764;

    // 0x141a69e08: and edx, eax
    *(bytes<0>*)<sym> = t765;

    // 0x141a69e0e: movzx eax, r12b
    *(bytes<0>*)<sym> = t766;
    *(bytes<0>*)<sym> = t767;

    // 0x141a69e12: shl eax, 0x1a
    *(bytes<0>*)<sym> = t768;

    // 0x141a69e15: or edx, eax
    *(bytes<0>*)<sym> = t769;

    // 0x141a69e22: mov dword ptr [rax + rcx], edx
    *(uint8_t*)0x7fff001fed3b = t770;
    *(uint8_t*)0x7fff001fed3a = t771;
    *(uint8_t*)0x7fff001fed39 = t772;
    *(uint32_t*)0x7fff001fed38 = v17830;

    // 0x141a69ea6: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v17963;

    // 0x141a69ee7: mov qword ptr [rbp - 0x138], rsi
    *(uint64_t*)0x7fff001fecf8 = v18034;

    // 0x141a69f0c: mov qword ptr [rbp - 0x130], rcx
    *(uint64_t*)0x7fff001fed00 = v18072;

    // 0x141a69f44: mov qword ptr [rbp - 0x1b8], r8
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v18134;

    // 0x141a69f7a: mov qword ptr [rbp - 0x198], rbx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v18194;

    // 0x141a69fed: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v18333;

    // 0x141a69ffe: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v18362;

    // 0x141a6a0d1: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v18604;

    // 0x141a6a0e4: mov dword ptr [rbp - 0x28], edi
    *(uint32_t*)0x7fff001fee08 = 0x24;

    // 0x141a6a0f5: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v18645;

    // 0x141a6a13e: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xeafc33743a1389e4;

    // 0x141a6a1b4: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v18806;

    // 0x141a6a1bf: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v18930;

    // 0x141a6a1f7: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v18986;

    // 0x141a6a208: mov qword ptr [rbp - 0x208], rax
    *(uint8_t*)0x7fff001fec2f = t773;
    *(uint8_t*)0x7fff001fec2e = t774;
    *(uint8_t*)0x7fff001fec2d = t775;
    *(uint8_t*)0x7fff001fec2c = t776;
    *(uint8_t*)0x7fff001fec2b = t777;
    *(uint8_t*)0x7fff001fec2a = t778;
    *(uint8_t*)0x7fff001fec29 = t779;
    *(uint64_t*)0x7fff001fec28 = v19022;

    // 0x141a6a299: mov ecx, r8d
    *(bytes<0>*)<sym> = t780;

    // 0x141a6a2c3: and edx, ecx
    *(bytes<0>*)<sym> = t781;

    // 0x141a6a2ce: mov eax, ecx
    *(bytes<0>*)<sym> = t782;

    // 0x141a6a2d0: and eax, 0x121bf95
    *(bytes<0>*)<sym> = t783;

    // 0x141a6a381: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v19551;

    // 0x141a6a3c8: cmp rax, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a6a3d4: cmp rbx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a6a3da: cmp r15, r11
    *(bytes<0>*)<sym> = v19454;

    // 0x141a6a3e1: cmp r15, rdi
    *(bytes<0>*)<sym> = v19454;

    // 0x141a6a494: mov eax, dword ptr [rbp - 0x180]
    *(bytes<0>*)<sym> = t784;

    // 0x141a6a4c3: and edi, edx
    *(bytes<0>*)<sym> = t785;

    // 0x141a6a4f2: cmp edx, 0x7030629b
    *(bytes<0>*)<sym> = t786;

    // 0x141a6a501: cmp rcx, rdi
    *(bytes<0>*)<sym> = t787;

    // 0x141a6a512: mov dword ptr [r10 + rdi], ebx
    *(uint32_t*)0x7fff001fed38 = 0x24;

    // 0x141a6a516: cmp rax, r11
    *(bytes<0>*)<sym> = v19954;

    // 0x141a6a519: adc r9d, 0
    *(bytes<0>*)<sym> = t788;

    // 0x141a6a51d: cmp rax, rsi
    *(bytes<0>*)<sym> = t789;

    // 0x141a6a520: sbb r9d, edx
    *(bytes<0>*)<sym> = t790;

    // 0x141a6a5c6: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v20325;

    // 0x141a6a5dd: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v20364;

    // 0x141a6a649: cmp rbx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a6a654: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a6a65a: cmp r10, r12
    *(bytes<0>*)<sym> = v20398;

    // 0x141a6a660: cmp r10, rdx
    *(bytes<0>*)<sym> = v20398;

    // 0x141a6a66e: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x19;
    *(uint8_t*)0x7fff001fee45 = 0xa3;
    *(uint8_t*)0x7fff001fee44 = 0x8e;
    *(uint8_t*)0x7fff001fee43 = 0x2;
    *(uint8_t*)0x7fff001fee42 = 0xbf;
    *(uint8_t*)0x7fff001fee41 = 0xd1;
    *(uint64_t*)0x7fff001fee40 = v20571;

    // 0x141a6a679: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t791;
    *(uint8_t*)0x7fff001fee4e = t792;
    *(uint8_t*)0x7fff001fee4d = t793;
    *(uint8_t*)0x7fff001fee4c = t794;
    *(uint8_t*)0x7fff001fee4b = t795;
    *(uint8_t*)0x7fff001fee4a = t796;
    *(uint8_t*)0x7fff001fee49 = t797;
    *(uint64_t*)0x7fff001fee48 = v20584;

    // 0x141a6a67e: mov qword ptr [r12 + 0x30], r14
    *(uint8_t*)0x7fff001fee77 = t798;
    *(uint8_t*)0x7fff001fee76 = t799;
    *(uint8_t*)0x7fff001fee75 = t800;
    *(uint8_t*)0x7fff001fee74 = t801;
    *(uint8_t*)0x7fff001fee73 = t802;
    *(uint8_t*)0x7fff001fee72 = t803;
    *(uint8_t*)0x7fff001fee71 = t804;
    *(uint64_t*)0x7fff001fee70 = v19867;

    // 0x141a6a683: mov qword ptr [r12 + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = t805;
    *(uint8_t*)0x7fff001fee96 = t806;
    *(uint8_t*)0x7fff001fee95 = t807;
    *(uint8_t*)0x7fff001fee94 = t808;
    *(uint8_t*)0x7fff001fee93 = t809;
    *(uint8_t*)0x7fff001fee92 = t810;
    *(uint8_t*)0x7fff001fee91 = t811;
    *(uint64_t*)0x7fff001fee90 = v19941;

    // 0x141a6a688: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t812;
    *(uint8_t*)0x7fff001fef2e = t813;
    *(uint8_t*)0x7fff001fef2d = t814;
    *(uint8_t*)0x7fff001fef2c = t815;
    *(uint8_t*)0x7fff001fef2b = t816;
    *(uint8_t*)0x7fff001fef2a = t817;
    *(uint8_t*)0x7fff001fef29 = t818;
    *(uint64_t*)0x7fff001fef28 = v20232;

    // 0x141a6a690: mov qword ptr [r12 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v20386;

    // 0x141a6a706: mov qword ptr [r12 + 0x128], rdx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v20766;

    // 0x141a6a744: mov qword ptr [rbp - 0x210], rdx
    *(uint8_t*)0x7fff001fec27 = t819;
    *(uint8_t*)0x7fff001fec26 = t820;
    *(uint8_t*)0x7fff001fec25 = t821;
    *(uint8_t*)0x7fff001fec24 = t822;
    *(uint8_t*)0x7fff001fec23 = t823;
    *(uint8_t*)0x7fff001fec22 = t824;
    *(uint8_t*)0x7fff001fec21 = t825;
    *(uint64_t*)0x7fff001fec20 = v20817;

    // 0x141a6a7fd: mov qword ptr [r12 + 0x150], rdi
    *(uint8_t*)0x7fff001fef97 = t826;
    *(uint8_t*)0x7fff001fef96 = t827;
    *(uint8_t*)0x7fff001fef95 = t828;
    *(uint8_t*)0x7fff001fef94 = t829;
    *(uint8_t*)0x7fff001fef93 = t830;
    *(uint8_t*)0x7fff001fef92 = t831;
    *(uint8_t*)0x7fff001fef91 = t832;
    *(uint64_t*)0x7fff001fef90 = v20994;

    // 0x141a6a824: mov qword ptr [r12 + 0x170], r13
    *(uint8_t*)0x7fff001fefb7 = t833;
    *(uint8_t*)0x7fff001fefb6 = t834;
    *(uint8_t*)0x7fff001fefb5 = t835;
    *(uint8_t*)0x7fff001fefb4 = t836;
    *(uint8_t*)0x7fff001fefb3 = t837;
    *(uint8_t*)0x7fff001fefb2 = t838;
    *(uint8_t*)0x7fff001fefb1 = t839;
    *(uint64_t*)0x7fff001fefb0 = v21053;

    // 0x141a6a8c1: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xe1;
    *(uint8_t*)0x7fff001fefde = 0x91;
    *(uint8_t*)0x7fff001fefdd = 0x8;
    *(uint8_t*)0x7fff001fefdc = 0xc9;
    *(uint8_t*)0x7fff001fefdb = 0xf3;
    *(uint8_t*)0x7fff001fefda = 0x5b;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v21230;

    // 0x140bff6cc: push rbp
    *(uint8_t*)0x7fff001fee37 = t840;
    *(uint8_t*)0x7fff001fee36 = t841;
    *(uint8_t*)0x7fff001fee35 = t842;
    *(uint8_t*)0x7fff001fee34 = t843;
    *(uint8_t*)0x7fff001fee33 = t844;
    *(uint8_t*)0x7fff001fee32 = t845;
    *(uint8_t*)0x7fff001fee31 = t846;
    *(uint64_t*)0x7fff001fee30 = v21361;

    // 0x140bff6db: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x19;
    *(uint8_t*)0x7fff001fed7d = 0xa3;
    *(uint8_t*)0x7fff001fed7c = 0x8e;
    *(uint8_t*)0x7fff001fed7b = 0x2;
    *(uint8_t*)0x7fff001fed7a = 0xbf;
    *(uint8_t*)0x7fff001fed79 = 0xd1;
    *(uint64_t*)0x7fff001fed78 = v21388;

    // 0x140bff6e7: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t847;
    *(uint8_t*)0x7fff001fee26 = t848;
    *(uint8_t*)0x7fff001fee25 = t849;
    *(uint8_t*)0x7fff001fee24 = t850;
    *(uint8_t*)0x7fff001fee23 = t851;
    *(uint8_t*)0x7fff001fee22 = t852;
    *(uint8_t*)0x7fff001fee21 = t853;
    *(uint64_t*)0x7fff001fee20 = v21401;

    // 0x140bff6f0: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t854;
    *(uint8_t*)0x7fff001fecd6 = t855;
    *(uint8_t*)0x7fff001fecd5 = t856;
    *(uint8_t*)0x7fff001fecd4 = t857;
    *(uint8_t*)0x7fff001fecd3 = t858;
    *(uint8_t*)0x7fff001fecd2 = t859;
    *(uint8_t*)0x7fff001fecd1 = t860;
    *(uint64_t*)0x7fff001fecd0 = v21414;

    // 0x140bff6fc: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t861;
    *(uint8_t*)0x7fff001fecc6 = t862;
    *(uint8_t*)0x7fff001fecc5 = t863;
    *(uint8_t*)0x7fff001fecc4 = t864;
    *(uint8_t*)0x7fff001fecc3 = t865;
    *(uint8_t*)0x7fff001fecc2 = t866;
    *(uint8_t*)0x7fff001fecc1 = t867;
    *(uint64_t*)0x7fff001fecc0 = v21427;

    // 0x140bff70b: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v21440;

    // 0x140bff730: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x3c599e548c1b7bfe;

    // 0x140bff739: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v21481;

    // 0x140bff74d: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v21502;

    // 0x140bff769: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t868;
    *(uint8_t*)0x7fff001fee06 = t869;
    *(uint8_t*)0x7fff001fee05 = t870;
    *(uint8_t*)0x7fff001fee04 = t871;
    *(uint8_t*)0x7fff001fee03 = t872;
    *(uint8_t*)0x7fff001fee02 = t873;
    *(uint8_t*)0x7fff001fee01 = t874;
    *(uint64_t*)0x7fff001fee00 = v21539;

    // 0x140bff787: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = t875;
    *(uint8_t*)0x7fff001fecce = t876;
    *(uint8_t*)0x7fff001feccd = t877;
    *(uint8_t*)0x7fff001feccc = t878;
    *(uint8_t*)0x7fff001feccb = t879;
    *(uint8_t*)0x7fff001fecca = t880;
    *(uint8_t*)0x7fff001fecc9 = t881;
    *(uint64_t*)0x7fff001fecc8 = v21574;

    // 0x140bff796: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v21587;

    // 0x140bff7a5: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v21600;

    // 0x140bff7b4: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t882;
    *(uint8_t*)0x7fff001fede6 = t883;
    *(uint8_t*)0x7fff001fede5 = t884;
    *(uint8_t*)0x7fff001fede4 = t885;
    *(uint8_t*)0x7fff001fede3 = t886;
    *(uint8_t*)0x7fff001fede2 = t887;
    *(uint8_t*)0x7fff001fede1 = t888;
    *(uint64_t*)0x7fff001fede0 = v21613;

    // 0x140bff7c0: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = t889;
    *(uint8_t*)0x7fff001fecae = t890;
    *(uint8_t*)0x7fff001fecad = t891;
    *(uint8_t*)0x7fff001fecac = t892;
    *(uint8_t*)0x7fff001fecab = t893;
    *(uint8_t*)0x7fff001fecaa = t894;
    *(uint8_t*)0x7fff001feca9 = t895;
    *(uint64_t*)0x7fff001feca8 = v21626;

    // 0x140bff7d5: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v21641;

    // 0x140bff7e5: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x103e32d2ac3726a;

    // 0x140bff7ee: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v21671;

    // 0x140bff7f2: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v21572;

    // 0x140bff802: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v21701;

    // 0x140bff874: mov dword ptr [rbp - 0x90], eax
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint32_t*)0x7fff001feda0 = 0x71;

    // 0x140bff8a5: mov qword ptr [rbp - 0x178], r12
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x7f;
    *(uint8_t*)0x7fff001fecbc = 0xff;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x1f;
    *(uint8_t*)0x7fff001fecb9 = 0xee;
    *(uint64_t*)0x7fff001fecb8 = v21002;

    // 0x140bff8cf: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v21796;

    // 0x140bff8dc: cmp r8d, esi
    *(bytes<0>*)<sym> = 0xffffff69;

    // 0x140bff8e2: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x10c;

    // 0x140bff8e7: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v22009;

    // 0x140bff8fa: cmp r12d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bff917: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v22084;

    // 0x140bff927: cmp eax, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bff92c: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v22127;

    // 0x140bff9aa: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v22177;

    // 0x140bff9f1: mov dword ptr [rbp - 0x8c], ebx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x20;
    *(uint8_t*)0x7fff001feda4 = 0x39;
    *(uint32_t*)0x7fff001feda4 = 0x2039;

    // 0x140bffa39: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bffa49: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v22475;

    // 0x140bffa82: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v22538;

    // 0x140bffafb: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x92;
    *(uint8_t*)0x7fff001fecfe = 0x3d;
    *(uint8_t*)0x7fff001fecfd = 0x6e;
    *(uint8_t*)0x7fff001fecfc = 0x84;
    *(uint8_t*)0x7fff001fecfb = 0xa8;
    *(uint8_t*)0x7fff001fecfa = 0xc2;
    *(uint8_t*)0x7fff001fecf9 = 0x57;
    *(uint64_t*)0x7fff001fecf8 = v22672;

    // 0x140bffb41: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0xe5;
    *(uint8_t*)0x7fff001fecf6 = 0xf3;
    *(uint8_t*)0x7fff001fecf5 = 0x6e;
    *(uint8_t*)0x7fff001fecf4 = 0x4c;
    *(uint8_t*)0x7fff001fecf3 = 0x1d;
    *(uint8_t*)0x7fff001fecf2 = 0x48;
    *(uint8_t*)0x7fff001fecf1 = 0x80;
    *(uint64_t*)0x7fff001fecf0 = v22754;

    // 0x140bffb50: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v22774;

    // 0x140bffbc3: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0xac;
    *(uint8_t*)0x7fff001fed06 = 0x48;
    *(uint8_t*)0x7fff001fed05 = 0x40;
    *(uint8_t*)0x7fff001fed04 = 0x3d;
    *(uint8_t*)0x7fff001fed03 = 0x90;
    *(uint8_t*)0x7fff001fed02 = 0x75;
    *(uint8_t*)0x7fff001fed01 = 0x7e;
    *(uint64_t*)0x7fff001fed00 = v22896;

    // 0x140bffc00: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v22925;

    // 0x140bffc3a: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0x29;
    *(uint8_t*)0x7fff001fed36 = 0xc;
    *(uint8_t*)0x7fff001fed35 = 0xf2;
    *(uint8_t*)0x7fff001fed34 = 0x8f;
    *(uint8_t*)0x7fff001fed33 = 0x31;
    *(uint8_t*)0x7fff001fed32 = 0xf0;
    *(uint8_t*)0x7fff001fed31 = 0x58;
    *(uint64_t*)0x7fff001fed30 = v23059;

    // 0x140bffc89: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x40;
    *(uint8_t*)0x7fff001fed42 = 0x1b;
    *(uint8_t*)0x7fff001fed41 = 0x8;
    *(uint64_t*)0x7fff001fed40 = v23138;

    // 0x140bffd4d: mov qword ptr [rbp - 0x110], r14
    *(uint8_t*)0x7fff001fed27 = t896;
    *(uint8_t*)0x7fff001fed26 = t897;
    *(uint8_t*)0x7fff001fed25 = t898;
    *(uint8_t*)0x7fff001fed24 = t899;
    *(uint8_t*)0x7fff001fed23 = t900;
    *(uint8_t*)0x7fff001fed22 = t901;
    *(uint8_t*)0x7fff001fed21 = t902;
    *(uint64_t*)0x7fff001fed20 = v23275;

    // 0x140bffd86: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = t903;
    *(uint8_t*)0x7fff001fed0e = t904;
    *(uint8_t*)0x7fff001fed0d = t905;
    *(uint8_t*)0x7fff001fed0c = t906;
    *(uint8_t*)0x7fff001fed0b = t907;
    *(uint8_t*)0x7fff001fed0a = t908;
    *(uint8_t*)0x7fff001fed09 = t909;
    *(uint64_t*)0x7fff001fed08 = v23418;

    // 0x140bffddc: cmp r10, rax
    *(bytes<0>*)<sym> = t910;

    // 0x140bffde7: and eax, edi
    *(bytes<0>*)<sym> = t911;

    // 0x140bffdec: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t912;
    *(uint8_t*)0x7fff001fedfe = t913;
    *(uint8_t*)0x7fff001fedfd = t914;
    *(uint8_t*)0x7fff001fedfc = t915;
    *(uint8_t*)0x7fff001fedfb = t916;
    *(uint8_t*)0x7fff001fedfa = t917;
    *(uint8_t*)0x7fff001fedf9 = t918;
    *(uint64_t*)0x7fff001fedf8 = v23535;

    // 0x140bffe20: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = 0xb6;
    *(uint8_t*)0x7fff001fed16 = 0x99;
    *(uint8_t*)0x7fff001fed15 = 0x84;
    *(uint8_t*)0x7fff001fed14 = 0x95;
    *(uint8_t*)0x7fff001fed13 = 0x37;
    *(uint8_t*)0x7fff001fed12 = 0x5c;
    *(uint8_t*)0x7fff001fed11 = 0xfc;
    *(uint64_t*)0x7fff001fed10 = v23606;

    // 0x140bfff32: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = 0xe1;
    *(uint8_t*)0x7fff001fed96 = 0x91;
    *(uint8_t*)0x7fff001fed95 = 0x8;
    *(uint8_t*)0x7fff001fed94 = 0xc9;
    *(uint8_t*)0x7fff001fed93 = 0xf3;
    *(uint8_t*)0x7fff001fed92 = 0x5b;
    *(uint8_t*)0x7fff001fed91 = 0x4;
    *(uint64_t*)0x7fff001fed90 = v23096;

    // 0x140bfff42: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v23940;

    // 0x140bfff62: and ecx, r8d
    *(bytes<0>*)<sym> = t919;

    // 0x140bfff68: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t920;
    *(uint8_t*)0x7fff001fedf6 = t921;
    *(uint8_t*)0x7fff001fedf5 = t922;
    *(uint8_t*)0x7fff001fedf4 = t923;
    *(uint8_t*)0x7fff001fedf3 = t924;
    *(uint8_t*)0x7fff001fedf2 = t925;
    *(uint8_t*)0x7fff001fedf1 = t926;
    *(uint64_t*)0x7fff001fedf0 = v23984;

    // 0x140bfff9b: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = t927;
    *(uint8_t*)0x7fff001fed3e = t928;
    *(uint8_t*)0x7fff001fed3d = t929;
    *(uint8_t*)0x7fff001fed3c = t930;
    *(uint8_t*)0x7fff001fed3b = t931;
    *(uint8_t*)0x7fff001fed3a = t932;
    *(uint8_t*)0x7fff001fed39 = t933;
    *(uint64_t*)0x7fff001fed38 = v24055;

    // 0x140bfffe8: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0x9a;
    *(uint8_t*)0x7fff001fed4e = 0x76;
    *(uint8_t*)0x7fff001fed4d = 0x63;
    *(uint8_t*)0x7fff001fed4c = 0x5e;
    *(uint8_t*)0x7fff001fed4b = 0x21;
    *(uint8_t*)0x7fff001fed4a = 0x7e;
    *(uint8_t*)0x7fff001fed49 = 0x7;
    *(uint64_t*)0x7fff001fed48 = v24152;

    // 0x140c00000: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t934;
    *(uint8_t*)0x7fff001fee0e = t935;
    *(uint8_t*)0x7fff001fee0d = t936;
    *(uint8_t*)0x7fff001fee0c = t937;
    *(uint8_t*)0x7fff001fee0b = t938;
    *(uint8_t*)0x7fff001fee0a = t939;
    *(uint8_t*)0x7fff001fee09 = t940;
    *(uint64_t*)0x7fff001fee08 = v24185;

    // 0x140c00018: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v24210;
```
