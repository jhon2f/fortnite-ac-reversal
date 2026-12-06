# Devirtualized pseudocode — chain driver_1404066c6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404066c6` |
| seed | `0x1d36d8fc7c75db0c` |
| insns_emulated | `4000` |
| expected_insns | `4143` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x141852499` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3465 |
| raw mem_writes | 3258 |
| stmts after lifting | 6723 |
| constant-only writes before fold | 4554 |
| constant-only writes after fold  | 4554 |
| byte-stores coalesced | 341 |
| stmts killed by DCE | 3301 |
| CSE duplicate RHS avoided | 130 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0x69b0abde3
   rcx = 0x0
   rdx = 0x1d2491682a562fc5
   r12 = 0x44bbaaab3aab366f
   r13 = 0x0
   rsp = 0x7fff001fed78
   rip = 0x14185249c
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
   t65 = (v11793 >> 0x2)
   t66 = zext<?>(v11802)
   t67 = (v11803 * v11785)
   t68 = zext<?>(v11833)
   t69 = zext<?>(v11862)
   t70 = zext<?>(v11867)
   t71 = zext<?>(v11882)
   t72 = zext<?>(v11894)
   t73 = zext<?>(v11902)
   t74 = zext<?>(v11911)
   t75 = zext<?>(v11920)
   t76 = zext<?>(v11923)
   t77 = zext<?>(v11932)
   t78 = zext<?>(v11939)
   t79 = zext<?>(v11947)
   t80 = zext<?>(v11955)
   t81 = zext<?>(v11963)
   t82 = zext<?>(v11966)
   t83 = zext<?>(v11976)
   t84 = zext<?>(v11993)
   t85 = zext<?>(v11998)
   t86 = concat(0x0, (((~(v12040) & ~(v12044)) == 1) ? 0x1 : 0x0))
   t87 = zext<?>(v12069)
   t88 = zext<?>(v12080)
   t89 = concat(0x0, ((v12112 == 1) ? 0x1 : 0x0))
   t90 = zext<?>(v12162)
   t91 = zext<?>(v12177)
   t92 = zext<?>(v12180)
   t93 = zext<?>(v12189)
   t94 = concat(0x0, (((~(v12206) & ~(v12210)) == 1) ? 0x1 : 0x0))
   t95 = zext<?>(v12216)
   t96 = zext<?>(v12227)
   t97 = zext<?>(v12236)
   t98 = zext<?>(v12247)
   t99 = zext<?>(v12255)
  t100 = zext<?>(v12276)
  t101 = zext<?>(v12279)
  t102 = zext<?>(v12300)
  t103 = zext<?>(v12303)
  t104 = concat(extract<63:8>(v12329), extract<7:0>(v12279))
  t105 = zext<?>(v12345)
  t106 = zext<?>(v12353)
  t107 = concat(0x0, (((~(v12372) & ~(v12376)) == 1) ? 0x1 : 0x0))
  t108 = zext<?>(v12380)
  t109 = concat(extract<63:8>(v12381), ((v12388 == 1) ? 0x1 : 0x0))
  t110 = concat(0x0, ((((~(v12040) & ~(v12044)) == 1) ? 0x1 : 0x0) & ((v12388 == 1) ? 0x1 : 0x0)))
  t111 = concat(0x0, (((((~(v12040) & ~(v12044)) == 1) ? 0x1 : 0x0) & ((v12388 == 1) ? 0x1 : 0x0)) | (((~(v12372) & ~(v12376)) == 1) ? 0x1 : 0x0)))
  t112 = concat(0x0, ((((((~(v12040) & ~(v12044)) == 1) ? 0x1 : 0x0) & ((v12388 == 1) ? 0x1 : 0x0)) | (((~(v12372) & ~(v12376)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v12279)))
  t113 = concat(0x0, ((v12419 == 1) ? 0x1 : 0x0))
  t114 = concat(0x0, (((v12112 == 1) ? 0x1 : 0x0) & ((v12419 == 1) ? 0x1 : 0x0)))
  t115 = concat(0x3, ((v12434 == 1) ? 0x1 : 0x0))
  t116 = concat(0x3, (((v12434 == 1) ? 0x1 : 0x0) | (((v12112 == 1) ? 0x1 : 0x0) & ((v12419 == 1) ? 0x1 : 0x0))))
  t117 = concat(extract<63:8>(v12329), 0x0)
  t118 = zext<?>(v12508)
  t119 = concat(extract<63:8>(v12509), (extract<7:0>((v12500 + v12500)) & 0x30))
  t120 = zext<?>(v12518)
  t121 = concat(extract<63:16>(v12519), (extract<15:0>(v12212) | extract<15:0>(v12189)))
  t122 = concat(extract<63:8>(v12190), ((v12526 == 1) ? 0x1 : 0x0))
  t123 = concat(0x0, ((((~(v12206) & ~(v12210)) == 1) ? 0x1 : 0x0) & ((v12526 == 1) ? 0x1 : 0x0)))
  t124 = concat(extract<63:8>(v12521), (((~(v12539) & ~(v12543)) == 1) ? 0x1 : 0x0))
  t125 = concat(extract<63:8>(v12521), ((((~(v12539) & ~(v12543)) == 1) ? 0x1 : 0x0) | ((((~(v12206) & ~(v12210)) == 1) ? 0x1 : 0x0) & ((v12526 == 1) ? 0x1 : 0x0))))
  t126 = concat(extract<63:8>(v12521), (((((~(v12539) & ~(v12543)) == 1) ? 0x1 : 0x0) | ((((~(v12206) & ~(v12210)) == 1) ? 0x1 : 0x0) & ((v12526 == 1) ? 0x1 : 0x0))) | (extract<7:0>((v12500 + v12500)) & 0x30)))
  t127 = concat(0x0, (((((((~(v12040) & ~(v12044)) == 1) ? 0x1 : 0x0) & ((v12388 == 1) ? 0x1 : 0x0)) | (((~(v12372) & ~(v12376)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v12279)) + (((v12434 == 1) ? 0x1 : 0x0) | (((v12112 == 1) ? 0x1 : 0x0) & ((v12419 == 1) ? 0x1 : 0x0)))))
  t128 = concat(0x0, ((((((((~(v12040) & ~(v12044)) == 1) ? 0x1 : 0x0) & ((v12388 == 1) ? 0x1 : 0x0)) | (((~(v12372) & ~(v12376)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v12279)) + (((v12434 == 1) ? 0x1 : 0x0) | (((v12112 == 1) ? 0x1 : 0x0) & ((v12419 == 1) ? 0x1 : 0x0)))) - (((((~(v12539) & ~(v12543)) == 1) ? 0x1 : 0x0) | ((((~(v12206) & ~(v12210)) == 1) ? 0x1 : 0x0) & ((v12526 == 1) ? 0x1 : 0x0))) | (extract<7:0>((v12500 + v12500)) & 0x30))))
  t129 = concat(0x0, (((((((((~(v12040) & ~(v12044)) == 1) ? 0x1 : 0x0) & ((v12388 == 1) ? 0x1 : 0x0)) | (((~(v12372) & ~(v12376)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v12279)) + (((v12434 == 1) ? 0x1 : 0x0) | (((v12112 == 1) ? 0x1 : 0x0) & ((v12419 == 1) ? 0x1 : 0x0)))) - (((((~(v12539) & ~(v12543)) == 1) ? 0x1 : 0x0) | ((((~(v12206) & ~(v12210)) == 1) ? 0x1 : 0x0) & ((v12526 == 1) ? 0x1 : 0x0))) | (extract<7:0>((v12500 + v12500)) & 0x30))) + 0x38))
  t130 = zext<?>(v12603)
  t131 = zext<?>(v12606)
  t132 = zext<?>(v12616)
  t133 = zext<?>(v12624)
  t134 = zext<?>(v12634)
  t135 = (v12676 >> 0x21)
  t136 = (0x50 + v12674)
  t137 = (v12685 & v12687)
  t138 = zext<?>(v12704)
  t139 = (v12705 << 0x21)
  t140 = (v12689 - v12720)
  t141 = (v12722 + v12713)
  t142 = (v12754 - v12740)
  t143 = (v12740 + v12720)
  t144 = (v12780 - v12720)
  t145 = (v12746 - v12790)
  t146 = (v12802 + v12720)
  t147 = zext<?>(v13704)
  t148 = zext<?>(v13754)
  t149 = zext<?>(v13762)
  t150 = zext<?>(v13781)
  t151 = zext<?>(v13792)
  t152 = zext<?>(v13979)
  t153 = zext<?>(v14026)
  t154 = zext<?>(v14045)
  t155 = zext<?>(v14060)
  t156 = concat(0x0, (((~(v15022) & ~(v15026)) == 1) ? 0x1 : 0x0))
  t157 = zext<?>(v15387)
  t158 = zext<?>(v15418)
  t159 = zext<?>(v15702)
  t160 = concat(extract<63:16>(v15731), (extract<15:0>(v15387) + zext<?>(v15725)))
  t161 = concat(0x0, (((~(v15752) & ~(v15756)) == 1) ? 0x1 : 0x0))
  t162 = zext<?>(v15767)
  t163 = zext<?>(v15775)
  t164 = zext<?>(v15778)
  t165 = zext<?>(v15793)
  t166 = zext<?>(v15804)
  t167 = zext<?>(v15813)
  t168 = zext<?>(v15824)
  t169 = zext<?>(v15832)
  t170 = zext<?>(v15878)
  t171 = zext<?>(v15893)
  t172 = concat(extract<63:8>(v15748), 0x0)
  t173 = concat(extract<63:8>(v15748), 0x1)
  t174 = concat(extract<63:8>(v16986), (((~(v16990) & ~(v16994)) == 1) ? 0x1 : 0x0))
  t175 = zext<?>(v16998)
  t176 = concat(extract<63:8>(v17003), ((v17016 == 1) ? 0x1 : 0x0))
  t177 = concat(extract<63:8>(v16999), ((((~(v15022) & ~(v15026)) == 1) ? 0x1 : 0x0) & ((v17016 == 1) ? 0x1 : 0x0)))
  t178 = concat(extract<63:8>(v16999), (((((~(v15022) & ~(v15026)) == 1) ? 0x1 : 0x0) & ((v17016 == 1) ? 0x1 : 0x0)) | (((~(v16990) & ~(v16994)) == 1) ? 0x1 : 0x0)))
  t179 = concat(extract<63:8>(v17253), extract<7:0>(v12279))
  t180 = concat(extract<63:8>(v17253), (extract<7:0>(v12279) + v17038))
  t181 = zext<?>(v17661)
  t182 = zext<?>(v17666)
  t183 = zext<?>(v17675)
  t184 = concat(extract<63:8>(v17676), ((v17689 == 1) ? 0x1 : 0x0))
  t185 = concat(extract<63:8>(v17662), ((((~(v15752) & ~(v15756)) == 1) ? 0x1 : 0x0) & ((v17689 == 1) ? 0x1 : 0x0)))
  t186 = concat(extract<63:8>(v17676), (((~(v17704) & ~(v17708)) == 1) ? 0x1 : 0x0))
  t187 = concat(extract<63:8>(v17676), ((((~(v17704) & ~(v17708)) == 1) ? 0x1 : 0x0) | ((((~(v15752) & ~(v15756)) == 1) ? 0x1 : 0x0) & ((v17689 == 1) ? 0x1 : 0x0))))
  t188 = zext<?>(v17739)
  t189 = zext<?>(v17747)
  t190 = concat(extract<63:8>(v17740), (extract<7:0>(v17739) | extract<7:0>((v17727 + v17727))))
  t191 = concat(extract<63:8>(v17740), ((extract<7:0>(v17739) | extract<7:0>((v17727 + v17727))) & 0x1b))
  t192 = concat(extract<63:8>(v17740), (((extract<7:0>(v17739) | extract<7:0>((v17727 + v17727))) & 0x1b) + ((((~(v17704) & ~(v17708)) == 1) ? 0x1 : 0x0) | ((((~(v15752) & ~(v15756)) == 1) ? 0x1 : 0x0) & ((v17689 == 1) ? 0x1 : 0x0)))))
  t193 = concat(extract<63:8>(v17253), ((extract<7:0>(v12279) + v17038) + zext<?>(v17774)))
  t194 = concat(extract<63:8>(v17253), (((extract<7:0>(v12279) + v17038) + zext<?>(v17774)) - (((extract<7:0>(v17739) | extract<7:0>((v17727 + v17727))) & 0x1b) + ((((~(v17704) & ~(v17708)) == 1) ? 0x1 : 0x0) | ((((~(v15752) & ~(v15756)) == 1) ? 0x1 : 0x0) & ((v17689 == 1) ? 0x1 : 0x0))))))
  t195 = zext<?>(v17800)
  t196 = concat(extract<63:8>(v17253), ((((extract<7:0>(v12279) + v17038) + zext<?>(v17774)) - (((extract<7:0>(v17739) | extract<7:0>((v17727 + v17727))) & 0x1b) + ((((~(v17704) & ~(v17708)) == 1) ? 0x1 : 0x0) | ((((~(v15752) & ~(v15756)) == 1) ? 0x1 : 0x0) & ((v17689 == 1) ? 0x1 : 0x0))))) + 0xd))
  t197 = zext<?>(v17817)
  t198 = zext<?>(v17820)
  t199 = zext<?>(v17828)
  t200 = (v18970 - v18972)
  t201 = (v19016 + v18972)
  t202 = zext<?>(v19240)
  t203 = zext<?>(v19334)
  t204 = (v19322 + v19332)
  t205 = (v19335 + v19335)
  t206 = (v19342 - v19350)
  t207 = zext<?>(v19366)
  t208 = zext<?>(v19369)
  t209 = (v19370 + v19370)
  t210 = -(v19377)
  t211 = (v19358 + v19385)
  t212 = (v19393 + 0x121bf95)
  t213 = (v19409 & v19411)
  t214 = (v19401 & v19420)
  t215 = (v19422 | v19413)
  t216 = (v19436 * v19429)
  t217 = (v19442 * v19429)
  t218 = (v19444 + v19411)
  t219 = (v19444 - v19580)
  t220 = (v19592 + v19584)
  t221 = (v19438 + v19606)
  t222 = (v19731 * v19725)
  t223 = (v19727 + v19584)
  t224 = (v19733 + v19584)
  t225 = (v19576 - v19606)
  t226 = (v19856 >> 0x36)
  t227 = (v19875 * v19858)
  t228 = (v19877 - v19854)
  t229 = (v19873 * v19854)
  t230 = zext<?>(v19947)
  t231 = zext<?>(v19997)
  t232 = (v19998 + v19998)
  t233 = (v19972 + v20015)
  t234 = (v20025 - v20005)
  t235 = (v20013 & v20035)
  t236 = (v20044 & v20035)
  t237 = (v20017 >> 0x1)
  t238 = concat(0x0, ((v20069 == 1) ? 0x1 : 0x0))
  t239 = (v20027 & v20035)
  t240 = concat(0x0, (((~(v20093) & ~(v20097)) == 1) ? 0x1 : 0x0))
  t241 = zext<?>(v20122)
  t242 = zext<?>(v20139)
  t243 = (v20140 << 0x21)
  t244 = (v20148 | v20077)
  t245 = (v20164 * v20155)
  t246 = (v20166 - v20170)
  t247 = (v20162 * v20170)
  t248 = (v20755 >> 0x36)
  t249 = (v20783 * v20757)
  t250 = (v20789 * v20757)
  t251 = (v20791 + v20753)
  t252 = (v20803 - v20242)
  t253 = (v20805 + v20813)
  t254 = (v20842 - v20850)
  t255 = (v20862 + v20854)
  t256 = (v20988 + v20785)
  t257 = (v20850 + v20323)
  t258 = zext<?>(v21429)
  t259 = zext<?>(v21434)
  t260 = (v21442 >> 0x1d)
  t261 = concat(0x0, ((v21462 == 1) ? 0x1 : 0x0))
  t262 = zext<?>(v21470)
  t263 = (v21479 << 0x1d)
  t264 = (v21435 | v21481)
  t265 = (v21495 >> 0x3a)
  t266 = concat(extract<63:8>(v21471), ((v21520 == 1) ? 0x1 : 0x0))
  t267 = concat(0x0, (((v21462 == 1) ? 0x1 : 0x0) & ((v21520 == 1) ? 0x1 : 0x0)))
  t268 = concat(0x0, ((((v21462 == 1) ? 0x1 : 0x0) & ((v21520 == 1) ? 0x1 : 0x0)) + extract<7:0>(v21508)))
  t269 = zext<?>(v21540)
  t270 = (v21541 << 0x3a)
  t271 = (v21488 & v21550)
  t272 = (v21552 | v21543)
  t273 = (v21612 - v21559)
  t274 = (v21610 - v21444)
  t275 = zext<?>(v22488)
  t276 = zext<?>(v22491)
  t277 = zext<?>(v22499)
  t278 = zext<?>(v22502)
  t279 = (v22510 >> 0x18)
  t280 = zext<?>(v22521)
  t281 = zext<?>(v22524)
  t282 = zext<?>(v22546)
  t283 = zext<?>(v22568)
  t284 = (v22547 << 0x18)
  t285 = (v22503 | v22576)
  t286 = (v22590 >> 0x30)
  t287 = concat(extract<63:16>(v22592), (extract<15:0>(v22592) + zext<?>(v22601)))
  t288 = (v22619 & v22583)
  t289 = zext<?>(v22629)
  t290 = (v22630 << 0x30)
  t291 = (v22621 | v22632)
  t292 = (v22646 - v22639)
  t293 = (v23189 ^ v23185)
  t294 = (v23191 * v23185)
  t295 = (v23202 >> 0x3c)
  t296 = (v23211 >> 0x20)
  t297 = (v23213 >> (zext<64>(extract<7:0>(v23204)) & 0x3f))
  t298 = (v23229 ^ v23227)
  t299 = (v23233 * v23227)
  t300 = (v23244 >> 0x3c)
  t301 = (v23253 >> 0x20)
  t302 = (v23255 >> (zext<64>(extract<7:0>(v23246)) & 0x3f))
  t303 = (v23220 ^ v23198)
  t304 = (v23269 * v23185)
  t305 = (v23262 ^ v23240)
  t306 = (v23280 * v23227)
  t307 = (v23287 ^ v23276)
  t308 = (v23298 ^ v23291)
  t309 = (v23309 ^ v23307)
  t310 = (v23311 * v23307)
  t311 = (v23322 >> 0x3c)
  t312 = (v23331 >> 0x20)
  t313 = (v23333 >> (zext<64>(extract<7:0>(v23324)) & 0x3f))
  t314 = (v23340 ^ v23318)
  t315 = (v23347 * v23307)
  t316 = (v23354 ^ v23276)
  t317 = (v23365 ^ v23358)
  t318 = (v23367 | v23300)
  t319 = concat(extract<63:8>(v23300), ((v23421 == 1) ? 0x1 : 0x0))
  t320 = (v23427 ^ v23425)
  t321 = (v23429 * v23425)
  t322 = (v23440 >> 0x3c)
  t323 = (v23449 >> 0x20)
  t324 = (v23451 >> (zext<64>(extract<7:0>(v23442)) & 0x3f))
  t325 = (v23458 ^ v23436)
  t326 = (v23474 * v23425)
  t327 = (v23481 ^ v23276)
  t328 = concat(0x0, ((v23509 == 1) ? 0x1 : 0x0))
  t329 = (v23539 ^ v23537)
  t330 = (v23541 * v23537)
  t331 = (v23552 >> 0x3c)
  t332 = (v23561 >> 0x20)
  t333 = (v23563 >> (zext<64>(extract<7:0>(v23554)) & 0x3f))
  t334 = (v23570 ^ v23548)
  t335 = (v23577 * v23537)
  t336 = (v23584 ^ v23276)
  t337 = (v23615 * v21680)
  t338 = (v23623 ^ v23621)
  t339 = (v23625 * v23621)
  t340 = (v23636 >> 0x3c)
  t341 = (v23645 >> 0x20)
  t342 = (v23647 >> (zext<64>(extract<7:0>(v23638)) & 0x3f))
  t343 = (v23661 + v23607)
  t344 = (v23654 ^ v23632)
  t345 = (v23693 * v23621)
  t346 = (v23706 ^ v23704)
  t347 = (v23708 * v23704)
  t348 = (v23719 >> 0x3c)
  t349 = (v23728 >> 0x20)
  t350 = (v23730 >> (zext<64>(extract<7:0>(v23721)) & 0x3f))
  t351 = (v23737 ^ v23715)
  t352 = (v23744 * v23704)
  t353 = (v23700 ^ v23751)
  t354 = (v23762 ^ v23755)
  t355 = (v23773 ^ v23771)
  t356 = (v23775 * v23771)
  t357 = (v23786 >> 0x3c)
  t358 = (v23795 >> 0x20)
  t359 = (v23797 >> (zext<64>(extract<7:0>(v23788)) & 0x3f))
  t360 = (v23804 ^ v23782)
  t361 = (v23811 * v23771)
  t362 = (v23818 ^ v23751)
  t363 = (v23829 ^ v23822)
  t364 = (v23831 | v23764)
  t365 = concat(extract<63:8>(v23822), ((v23860 == 1) ? 0x1 : 0x0))
  t366 = concat(extract<63:8>(v23822), 0x0)
  t367 = (v23884 ^ v23871)
  t368 = (v23886 * v23871)
  t369 = (v23897 >> 0x3c)
  t370 = (v23906 >> 0x20)
  t371 = (v23908 >> (zext<64>(extract<7:0>(v23899)) & 0x3f))
  t372 = (v23915 ^ v23893)
  t373 = (v23922 * v23871)
  t374 = (v23929 ^ v23751)
  t375 = concat(0x0, ((v23955 == 1) ? 0x1 : 0x0))
  t376 = (v23617 ^ v23959)
  t377 = (v23961 * v23959)
  t378 = (v23972 >> 0x3c)
  t379 = (v23981 >> 0x20)
  t380 = (v23983 >> (zext<64>(extract<7:0>(v23974)) & 0x3f))
  t381 = (v23990 ^ v23968)
  t382 = (v24006 * v23959)
  t383 = (v24013 ^ v23751)
  t384 = (v24050 + v24042)
  t385 = (v24255 & v24257)
  t386 = (v24259 + v24259)
  t387 = (v24274 + v24257)
  t388 = extract<63:56>(v2048)
  t389 = extract<55:48>(v2048)
  t390 = extract<47:40>(v2048)
  t391 = extract<39:32>(v2048)
  t392 = extract<31:24>(v2048)
  t393 = extract<23:16>(v2048)
  t394 = extract<15:8>(v2048)
  t395 = extract<63:56>(v2050)
  t396 = extract<55:48>(v2050)
  t397 = extract<47:40>(v2050)
  t398 = extract<39:32>(v2050)
  t399 = extract<31:24>(v2050)
  t400 = extract<23:16>(v2050)
  t401 = extract<15:8>(v2050)
  t402 = extract<63:56>(v2054)
  t403 = extract<55:48>(v2054)
  t404 = extract<47:40>(v2054)
  t405 = extract<39:32>(v2054)
  t406 = extract<31:24>(v2054)
  t407 = extract<23:16>(v2054)
  t408 = extract<15:8>(v2054)
  t409 = extract<63:56>(v2058)
  t410 = extract<55:48>(v2058)
  t411 = extract<47:40>(v2058)
  t412 = extract<39:32>(v2058)
  t413 = extract<31:24>(v2058)
  t414 = extract<23:16>(v2058)
  t415 = extract<15:8>(v2058)
  t416 = extract<63:56>(v2056)
  t417 = extract<55:48>(v2056)
  t418 = extract<47:40>(v2056)
  t419 = extract<39:32>(v2056)
  t420 = extract<31:24>(v2056)
  t421 = extract<23:16>(v2056)
  t422 = extract<15:8>(v2056)
  t423 = extract<63:56>(v2051)
  t424 = extract<55:48>(v2051)
  t425 = extract<47:40>(v2051)
  t426 = extract<39:32>(v2051)
  t427 = extract<31:24>(v2051)
  t428 = extract<23:16>(v2051)
  t429 = extract<15:8>(v2051)
  t430 = extract<63:56>(v2053)
  t431 = extract<55:48>(v2053)
  t432 = extract<47:40>(v2053)
  t433 = extract<39:32>(v2053)
  t434 = extract<31:24>(v2053)
  t435 = extract<23:16>(v2053)
  t436 = extract<15:8>(v2053)
  t437 = extract<63:56>(v2055)
  t438 = extract<55:48>(v2055)
  t439 = extract<47:40>(v2055)
  t440 = extract<39:32>(v2055)
  t441 = extract<31:24>(v2055)
  t442 = extract<23:16>(v2055)
  t443 = extract<15:8>(v2055)
  t444 = extract<63:56>(v2057)
  t445 = extract<55:48>(v2057)
  t446 = extract<47:40>(v2057)
  t447 = extract<39:32>(v2057)
  t448 = extract<31:24>(v2057)
  t449 = extract<23:16>(v2057)
  t450 = extract<15:8>(v2057)
  t451 = extract<63:56>(v2403)
  t452 = extract<55:48>(v2403)
  t453 = extract<47:40>(v2403)
  t454 = extract<39:32>(v2403)
  t455 = extract<31:24>(v2403)
  t456 = extract<23:16>(v2403)
  t457 = extract<15:8>(v2403)
  t458 = extract<63:56>(v2059)
  t459 = extract<55:48>(v2059)
  t460 = extract<47:40>(v2059)
  t461 = extract<39:32>(v2059)
  t462 = extract<31:24>(v2059)
  t463 = extract<23:16>(v2059)
  t464 = extract<15:8>(v2059)
  t465 = extract<63:56>(v2049)
  t466 = extract<55:48>(v2049)
  t467 = extract<47:40>(v2049)
  t468 = extract<39:32>(v2049)
  t469 = extract<31:24>(v2049)
  t470 = extract<23:16>(v2049)
  t471 = extract<15:8>(v2049)
  t472 = extract<63:56>(v3577)
  t473 = extract<55:48>(v3577)
  t474 = extract<47:40>(v3577)
  t475 = extract<39:32>(v3577)
  t476 = extract<31:24>(v3577)
  t477 = extract<23:16>(v3577)
  t478 = extract<15:8>(v3577)
  t479 = extract<63:56>(v4469)
  t480 = extract<55:48>(v4469)
  t481 = extract<47:40>(v4469)
  t482 = extract<39:32>(v4469)
  t483 = extract<31:24>(v4469)
  t484 = extract<23:16>(v4469)
  t485 = extract<15:8>(v4469)
  t486 = extract<63:56>(v4482)
  t487 = extract<55:48>(v4482)
  t488 = extract<47:40>(v4482)
  t489 = extract<39:32>(v4482)
  t490 = extract<31:24>(v4482)
  t491 = extract<23:16>(v4482)
  t492 = extract<15:8>(v4482)
  t493 = extract<63:56>(v4495)
  t494 = extract<55:48>(v4495)
  t495 = extract<47:40>(v4495)
  t496 = extract<39:32>(v4495)
  t497 = extract<31:24>(v4495)
  t498 = extract<23:16>(v4495)
  t499 = extract<15:8>(v4495)
  t500 = extract<63:56>(v4521)
  t501 = extract<55:48>(v4521)
  t502 = extract<47:40>(v4521)
  t503 = extract<39:32>(v4521)
  t504 = extract<31:24>(v4521)
  t505 = extract<23:16>(v4521)
  t506 = extract<15:8>(v4521)
  t507 = extract<63:56>(v4534)
  t508 = extract<55:48>(v4534)
  t509 = extract<47:40>(v4534)
  t510 = extract<39:32>(v4534)
  t511 = extract<31:24>(v4534)
  t512 = extract<23:16>(v4534)
  t513 = extract<15:8>(v4534)
  t514 = extract<63:56>(v4547)
  t515 = extract<55:48>(v4547)
  t516 = extract<47:40>(v4547)
  t517 = extract<39:32>(v4547)
  t518 = extract<31:24>(v4547)
  t519 = extract<23:16>(v4547)
  t520 = extract<15:8>(v4547)
  t521 = extract<31:0>(v7696)
  t522 = extract<31:0>(v7706)
  t523 = (v7781 & 0x1fff)
  t524 = (v7727 & 0x1fff)
  t525 = (v7727 & 0x940)
  t526 = (v7806 + v7806)
  t527 = -(v7816)
  t528 = extract<31:0>((v7732 + v7826))
  t529 = (v7834 + 0x940)
  t530 = extract<31:0>((v7732 + v7814))
  t531 = (v7846 & 0x1fff)
  t532 = (v7837 & 0x1fff)
  t533 = extract<63:56>(v7784)
  t534 = extract<55:48>(v7784)
  t535 = extract<47:40>(v7784)
  t536 = extract<39:32>(v7784)
  t537 = extract<31:24>(v7784)
  t538 = extract<23:16>(v7784)
  t539 = extract<15:8>(v7784)
  t540 = extract<31:0>(v7926)
  t541 = (v7939 >> 0xd)
  t542 = (v7942 & 0x1fff)
  t543 = (v7976 >> 0xc)
  t544 = (v7861 - 0x940)
  t545 = extract<31:0>((v8073 + v8054))
  t546 = extract<63:56>(v8092)
  t547 = extract<55:48>(v8092)
  t548 = extract<47:40>(v8092)
  t549 = extract<39:32>(v8092)
  t550 = extract<31:24>((v8073 + v8054))
  t551 = extract<23:16>((v8073 + v8054))
  t552 = extract<15:8>((v8073 + v8054))
  t553 = (v7942 + v7942)
  t554 = (v8105 & 0x97c)
  t555 = (extract<15:0>(v7869) - extract<15:0>(v7861))
  t556 = (0x14be + v8091)
  t557 = (v8141 - extract<31:0>(v8137))
  t558 = (v8152 - v8114)
  t559 = (v8161 << 0xd)
  t560 = (v8172 | v7869)
  t561 = extract<31:24>(v8180)
  t562 = extract<23:16>(v8180)
  t563 = extract<15:8>(v8180)
  t564 = (v8141 & 0x1fff)
  t565 = extract<31:24>(v8195)
  t566 = extract<23:16>(v8195)
  t567 = extract<15:8>(v8195)
  t568 = (v8161 & 0x1fff)
  t569 = extract<31:0>(v8240)
  t570 = (v8242 >> 0x1a)
  t571 = (v8267 >> 0x19)
  t572 = (v8195 - 0x14be)
  t573 = (extract<31:0>((v8073 + v8054)) & 0x1fff)
  t574 = (v8083 >> 0xc)
  t575 = extract<31:0>((v8395 + v8395))
  t576 = (extract<15:0>(v8210) - extract<15:0>(v8195))
  t577 = (v8114 | extract<31:0>(v8137))
  t578 = -(v8475)
  t579 = (v8483 & 0x1fff)
  t580 = (((((((v8048 == 1) ? 0x1 : 0x0) & ((v8422 == 1) ? 0x1 : 0x0)) | ((v8409 == 1) ? 0x1 : 0x0)) + extract<7:0>(v8245)) - ((((((~(v8131) & ~(v8135)) == 1) ? 0x1 : 0x0) & ((v8497 == 1) ? 0x1 : 0x0)) | (((~(v8467) & ~(v8471)) == 1) ? 0x1 : 0x0)) + ((extract<7:0>(v8426) | extract<7:0>((v8395 + v8395))) & 0xd))) + 0x26)
  t581 = zext<?>(v8547)
  t582 = (v8548 << 0x1a)
  t583 = (v8180 & 0x3ffffff)
  t584 = (v8563 | v8551)
  t585 = extract<31:24>(v8571)
  t586 = extract<23:16>(v8571)
  t587 = extract<15:8>(v8571)
  t588 = (0xe4243f6c - v8571)
  t589 = extract<31:0>(v11795)
  t590 = extract<31:0>(v11805)
  t591 = extract<31:0>(v11842)
  t592 = (v11862 & 0x1fff)
  t593 = extract<31:24>(v11867)
  t594 = extract<23:16>(v11867)
  t595 = extract<15:8>(v11867)
  t596 = extract<7:0>(v11867)
  t597 = (v11833 & 0x1fff)
  t598 = (v11833 & 0x536)
  t599 = (v11894 + v11894)
  t600 = -(v11902)
  t601 = extract<31:0>((v11854 + v11912))
  t602 = (v11920 + 0x536)
  t603 = extract<31:0>((v11854 + v11890))
  t604 = (v11932 & 0x1fff)
  t605 = (v11923 & 0x1fff)
  t606 = (v11963 >> 0xd)
  t607 = (v11966 & 0x1fff)
  t608 = extract<31:24>(v11976)
  t609 = extract<23:16>(v11976)
  t610 = extract<15:8>(v11976)
  t611 = extract<7:0>(v11976)
  t612 = (v11993 >> 0xc)
  t613 = extract<31:24>(v11998)
  t614 = extract<23:16>(v11998)
  t615 = extract<15:8>(v11998)
  t616 = extract<7:0>(v11998)
  t617 = -(extract<15:0>(v11882))
  t618 = extract<63:56>(v11967)
  t619 = extract<55:48>(v11967)
  t620 = extract<47:40>(v11967)
  t621 = extract<39:32>(v11967)
  t622 = extract<31:24>(v11966)
  t623 = extract<23:16>(v11966)
  t624 = extract<15:8>(v11966)
  t625 = (v11966 + extract<31:0>(v12046))
  t626 = (v12069 & 0x1fff)
  t627 = extract<31:24>(v12080)
  t628 = extract<23:16>(v12080)
  t629 = extract<15:8>(v12080)
  t630 = (v11947 - 0x536)
  t631 = extract<31:24>(v12162)
  t632 = extract<23:16>(v12162)
  t633 = extract<15:8>(v12162)
  t634 = extract<31:0>((v12152 + v12118))
  t635 = (v12069 + v12069)
  t636 = (v12180 & 0x60c)
  t637 = (extract<15:0>(v11955) - extract<15:0>(v11947))
  t638 = (0x306 + v12177)
  t639 = (v12216 - extract<31:0>(v12212))
  t640 = (v12227 - v12189)
  t641 = (v12236 << 0xd)
  t642 = (v12247 | v11955)
  t643 = extract<63:56>(v11996)
  t644 = extract<55:48>(v11996)
  t645 = extract<47:40>(v11996)
  t646 = extract<39:32>(v11996)
  t647 = extract<31:24>(v11996)
  t648 = extract<23:16>(v11996)
  t649 = extract<15:8>(v11996)
  t650 = extract<31:0>(v12263)
  t651 = (v12276 >> 0x1a)
  t652 = extract<63:56>(v12280)
  t653 = extract<55:48>(v12280)
  t654 = extract<47:40>(v12280)
  t655 = extract<39:32>(v12280)
  t656 = extract<31:24>(v12279)
  t657 = extract<23:16>(v12279)
  t658 = extract<15:8>(v12279)
  t659 = (v12300 >> 0x19)
  t660 = extract<31:24>(v12303)
  t661 = extract<23:16>(v12303)
  t662 = extract<15:8>(v12303)
  t663 = extract<7:0>(v12303)
  t664 = (v12216 & 0x1fff)
  t665 = (v12236 & 0x1fff)
  t666 = extract<31:24>(v12353)
  t667 = extract<23:16>(v12353)
  t668 = extract<15:8>(v12353)
  t669 = -(extract<15:0>(v12080))
  t670 = extract<31:0>((v12046 + v11967))
  t671 = (v12380 & 0x1fff)
  t672 = (v12177 & 0x1fff)
  t673 = (v12345 - 0x306)
  t674 = extract<31:0>((v12500 + v12500))
  t675 = extract<31:0>(v12212)
  t676 = (extract<15:0>(v12353) - extract<15:0>(v12345))
  t677 = (((((((((~(v12040) & ~(v12044)) == 1) ? 0x1 : 0x0) & ((v12388 == 1) ? 0x1 : 0x0)) | (((~(v12372) & ~(v12376)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v12279)) + (((v12434 == 1) ? 0x1 : 0x0) | (((v12112 == 1) ? 0x1 : 0x0) & ((v12419 == 1) ? 0x1 : 0x0)))) - (((((~(v12539) & ~(v12543)) == 1) ? 0x1 : 0x0) | ((((~(v12206) & ~(v12210)) == 1) ? 0x1 : 0x0) & ((v12526 == 1) ? 0x1 : 0x0))) | (extract<7:0>((v12500 + v12500)) & 0x30))) + 0x38)
  t678 = zext<?>(v12602)
  t679 = (v12603 << 0x1a)
  t680 = (v12255 & 0x3ffffff)
  t681 = (v12616 | v12606)
  t682 = (v12624 - 0xc119245d)
  t683 = (v12689 - 0x50)
  t684 = (extract<31:0>(v12678) + zext<?>(v12698))
  t685 = extract<63:56>(v12804)
  t686 = extract<55:48>(v12804)
  t687 = extract<47:40>(v12804)
  t688 = extract<39:32>(v12804)
  t689 = extract<31:24>(v12804)
  t690 = extract<23:16>(v12804)
  t691 = extract<15:8>(v12804)
  t692 = extract<63:56>(v12931)
  t693 = extract<55:48>(v12931)
  t694 = extract<47:40>(v12931)
  t695 = extract<39:32>(v12931)
  t696 = extract<31:24>(v12931)
  t697 = extract<23:16>(v12931)
  t698 = extract<15:8>(v12931)
  t699 = extract<31:0>(v13702)
  t700 = (v13704 & 0x729)
  t701 = (v13754 + v13754)
  t702 = (v13704 + 0x1729)
  t703 = (v13781 - v13762)
  t704 = (v13704 & 0x1fff)
  t705 = extract<31:24>(v13979)
  t706 = extract<23:16>(v13979)
  t707 = extract<15:8>(v13979)
  t708 = extract<63:56>(v14027)
  t709 = extract<55:48>(v14027)
  t710 = extract<47:40>(v14027)
  t711 = extract<39:32>(v14027)
  t712 = extract<31:24>(v14026)
  t713 = extract<23:16>(v14026)
  t714 = extract<15:8>(v14026)
  t715 = (v13781 & 0x1fff)
  t716 = extract<31:24>(v14045)
  t717 = extract<23:16>(v14045)
  t718 = extract<15:8>(v14045)
  t719 = extract<7:0>(v14045)
  t720 = (v13792 & 0x1fff)
  t721 = extract<31:24>(v14060)
  t722 = extract<23:16>(v14060)
  t723 = extract<15:8>(v14060)
  t724 = extract<7:0>(v14060)
  t725 = (extract<15:0>(v11867) - extract<15:0>(v13979))
  t726 = extract<31:0>(v15028)
  t727 = (v11966 + extract<31:0>(v15028))
  t728 = (v15387 & 0x1fff)
  t729 = extract<31:24>(v15418)
  t730 = extract<23:16>(v15418)
  t731 = extract<15:8>(v15418)
  t732 = extract<31:24>(v15702)
  t733 = extract<23:16>(v15702)
  t734 = extract<15:8>(v15702)
  t735 = extract<7:0>(v15702)
  t736 = (extract<15:0>(v14045) - extract<15:0>(v14026))
  t737 = (extract<15:0>(v14060) - extract<15:0>(v14045))
  t738 = extract<31:0>(v15758)
  t739 = (v14026 >> 0xc)
  t740 = extract<31:0>((v15768 + (v15692 * 0x2)))
  t741 = (v15775 & 0x1ad7)
  t742 = extract<31:24>(v15778)
  t743 = extract<23:16>(v15778)
  t744 = extract<15:8>(v15778)
  t745 = (extract<31:0>(v15733) + 0x1d6b)
  t746 = (v15793 - extract<31:0>(v15758))
  t747 = (v15804 - v15778)
  t748 = (v15813 << 0xd)
  t749 = (v15824 | v14060)
  t750 = extract<31:24>(v15832)
  t751 = extract<23:16>(v15832)
  t752 = extract<15:8>(v15832)
  t753 = extract<7:0>(v15832)
  t754 = (v15793 & 0x1fff)
  t755 = extract<31:24>(v15878)
  t756 = extract<23:16>(v15878)
  t757 = extract<15:8>(v15878)
  t758 = (v15813 & 0x1fff)
  t759 = extract<31:24>(v15893)
  t760 = extract<23:16>(v15893)
  t761 = extract<15:8>(v15893)
  t762 = (extract<15:0>(v11976) - extract<15:0>(v15418))
  t763 = (v16998 & 0x1fff)
  t764 = extract<31:0>(v17027)
  t765 = (v15778 + v17661)
  t766 = -(v17666)
  t767 = (v17675 & 0x1fff)
  t768 = (extract<15:0>(v15893) - extract<15:0>(v15878))
  t769 = (v15702 >> 0xc)
  t770 = extract<31:0>((v17727 + v17727))
  t771 = (extract<15:0>(v15878) - extract<15:0>(v15702))
  t772 = (v15832 & 0x3ffffff)
  t773 = ((((extract<7:0>(v12279) + v17038) + zext<?>(v17774)) - (((extract<7:0>(v17739) | extract<7:0>((v17727 + v17727))) & 0x1b) + ((((~(v17704) & ~(v17708)) == 1) ? 0x1 : 0x0) | ((((~(v15752) & ~(v15756)) == 1) ? 0x1 : 0x0) & ((v17689 == 1) ? 0x1 : 0x0))))) + 0xd)
  t774 = zext<?>(v17816)
  t775 = (v17817 << 0x1a)
  t776 = (v17800 | v17820)
  t777 = extract<31:24>(v17828)
  t778 = extract<23:16>(v17828)
  t779 = extract<15:8>(v17828)
  t780 = extract<63:56>(v19020)
  t781 = extract<55:48>(v19020)
  t782 = extract<47:40>(v19020)
  t783 = extract<39:32>(v19020)
  t784 = extract<31:24>(v19020)
  t785 = extract<23:16>(v19020)
  t786 = extract<15:8>(v19020)
  t787 = extract<31:0>(v19238)
  t788 = (0x5fa54700 & v19240)
  t789 = extract<31:0>(v19358)
  t790 = (v19366 & 0x121bf95)
  t791 = extract<31:0>(v11996)
  t792 = (0xd91067fa & v19947)
  t793 = (extract<31:0>(v20053) - 0x7030629b)
  t794 = (v20077 - v20046)
  t795 = (extract<31:0>(v20075) + zext<?>(v20116))
  t796 = (v19952 - v20037)
  t797 = (v20122 - (extract<31:0>(v20099) + zext<?>(v20133)))
  t798 = extract<63:56>(v20582)
  t799 = extract<55:48>(v20582)
  t800 = extract<47:40>(v20582)
  t801 = extract<39:32>(v20582)
  t802 = extract<31:24>(v20582)
  t803 = extract<23:16>(v20582)
  t804 = extract<15:8>(v20582)
  t805 = extract<63:56>(v19865)
  t806 = extract<55:48>(v19865)
  t807 = extract<47:40>(v19865)
  t808 = extract<39:32>(v19865)
  t809 = extract<31:24>(v19865)
  t810 = extract<23:16>(v19865)
  t811 = extract<15:8>(v19865)
  t812 = extract<63:56>(v19939)
  t813 = extract<55:48>(v19939)
  t814 = extract<47:40>(v19939)
  t815 = extract<39:32>(v19939)
  t816 = extract<31:24>(v19939)
  t817 = extract<23:16>(v19939)
  t818 = extract<15:8>(v19939)
  t819 = extract<63:56>(v20230)
  t820 = extract<55:48>(v20230)
  t821 = extract<47:40>(v20230)
  t822 = extract<39:32>(v20230)
  t823 = extract<31:24>(v20230)
  t824 = extract<23:16>(v20230)
  t825 = extract<15:8>(v20230)
  t826 = extract<63:56>(v20815)
  t827 = extract<55:48>(v20815)
  t828 = extract<47:40>(v20815)
  t829 = extract<39:32>(v20815)
  t830 = extract<31:24>(v20815)
  t831 = extract<23:16>(v20815)
  t832 = extract<15:8>(v20815)
  t833 = extract<63:56>(v20992)
  t834 = extract<55:48>(v20992)
  t835 = extract<47:40>(v20992)
  t836 = extract<39:32>(v20992)
  t837 = extract<31:24>(v20992)
  t838 = extract<23:16>(v20992)
  t839 = extract<15:8>(v20992)
  t840 = extract<63:56>(v21051)
  t841 = extract<55:48>(v21051)
  t842 = extract<47:40>(v21051)
  t843 = extract<39:32>(v21051)
  t844 = extract<31:24>(v21051)
  t845 = extract<23:16>(v21051)
  t846 = extract<15:8>(v21051)
  t847 = extract<63:56>(v21359)
  t848 = extract<55:48>(v21359)
  t849 = extract<47:40>(v21359)
  t850 = extract<39:32>(v21359)
  t851 = extract<31:24>(v21359)
  t852 = extract<23:16>(v21359)
  t853 = extract<15:8>(v21359)
  t854 = extract<63:56>(v21399)
  t855 = extract<55:48>(v21399)
  t856 = extract<47:40>(v21399)
  t857 = extract<39:32>(v21399)
  t858 = extract<31:24>(v21399)
  t859 = extract<23:16>(v21399)
  t860 = extract<15:8>(v21399)
  t861 = extract<63:56>(v21412)
  t862 = extract<55:48>(v21412)
  t863 = extract<47:40>(v21412)
  t864 = extract<39:32>(v21412)
  t865 = extract<31:24>(v21412)
  t866 = extract<23:16>(v21412)
  t867 = extract<15:8>(v21412)
  t868 = extract<31:0>((0x40 + v21425))
  t869 = (v21429 & 0x1fffffff)
  t870 = (v21434 - 0x40)
  t871 = (extract<31:0>(v21446) + extract<31:0>(v21468))
  t872 = extract<63:56>(v21444)
  t873 = extract<55:48>(v21444)
  t874 = extract<47:40>(v21444)
  t875 = extract<39:32>(v21444)
  t876 = extract<31:24>(v21444)
  t877 = extract<23:16>(v21444)
  t878 = extract<15:8>(v21444)
  t879 = (v21470 & 0x1fffffff)
  t880 = ((((v21462 == 1) ? 0x1 : 0x0) & ((v21520 == 1) ? 0x1 : 0x0)) + extract<7:0>(v21508))
  t881 = zext<?>(v21539)
  t882 = extract<63:56>(v21626)
  t883 = extract<55:48>(v21626)
  t884 = extract<47:40>(v21626)
  t885 = extract<39:32>(v21626)
  t886 = extract<31:24>(v21626)
  t887 = extract<23:16>(v21626)
  t888 = extract<15:8>(v21626)
  t889 = extract<63:56>(v21654)
  t890 = extract<55:48>(v21654)
  t891 = extract<47:40>(v21654)
  t892 = extract<39:32>(v21654)
  t893 = extract<31:24>(v21654)
  t894 = extract<23:16>(v21654)
  t895 = extract<15:8>(v21654)
  t896 = extract<63:56>(v21680)
  t897 = extract<55:48>(v21680)
  t898 = extract<47:40>(v21680)
  t899 = extract<39:32>(v21680)
  t900 = extract<31:24>(v21680)
  t901 = extract<23:16>(v21680)
  t902 = extract<15:8>(v21680)
  t903 = extract<31:0>(v22486)
  t904 = (v22488 & 0xffffff)
  t905 = extract<31:0>((0x1c + v22486))
  t906 = (v22499 & 0xffffff)
  t907 = extract<31:0>(v22514)
  t908 = (v22521 & 0xffffff)
  t909 = (v22502 - v22491)
  t910 = (extract<31:0>(v22514) + zext<?>(v22534))
  t911 = (0xffffff & v22546)
  t912 = (v22568 - v22524)
  t913 = (extract<15:0>(v22592) + zext<?>(v22601))
  t914 = zext<?>(v22628)
  t915 = extract<63:56>(v22656)
  t916 = extract<55:48>(v22656)
  t917 = extract<47:40>(v22656)
  t918 = extract<39:32>(v22656)
  t919 = extract<31:24>(v22656)
  t920 = extract<23:16>(v22656)
  t921 = extract<15:8>(v22656)
  t922 = (v23494 - v23501)
  t923 = extract<63:56>(v23617)
  t924 = extract<55:48>(v23617)
  t925 = extract<47:40>(v23617)
  t926 = extract<39:32>(v23617)
  t927 = extract<31:24>(v23617)
  t928 = extract<23:16>(v23617)
  t929 = extract<15:8>(v23617)
  t930 = (v23933 - v23940)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400e03c0: mov rax, qword ptr [r12]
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
    r9 = v2940;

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

    // 0x141a67893: sub rsi, r8
    rsi = v4622;

    // 0x141a678a3: lea rcx, [r8 + rdx]
    rcx = v4582;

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

    // 0x141a6792f: sub rcx, rax
    rcx = v4775;

    // 0x141a6793f: add rax, r12
    rax = v4612;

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

    // 0x141a679c8: sub rcx, rdi
    rcx = v4940;

    // 0x141a679e9: mov rdx, r10
    rdx = v4906;

    // 0x141a67a0c: imul rsi, rax
    rsi = v5013;

    // 0x141a67a20: mov rdx, r10
    rdx = v4906;

    // 0x141a67a33: imul rsi, r9
    rsi = v5072;

    // 0x141a67a45: sub rcx, rdi
    rcx = v5092;

    // 0x141a67a66: mov rdx, r10
    rdx = v4906;

    // 0x141a67a89: imul rsi, rax
    rsi = v5165;

    // 0x141a67a9d: mov rdx, r10
    rdx = v4906;

    // 0x141a67ab0: imul rsi, r9
    rsi = v5224;

    // 0x141a67ac2: sub rcx, rdi
    rcx = v5244;

    // 0x141a67ae3: mov rdx, r10
    rdx = v4906;

    // 0x141a67b06: imul rsi, rax
    rsi = v5317;

    // 0x141a67b1a: mov rdx, r10
    rdx = v4906;

    // 0x141a67b2d: imul rsi, r8
    rsi = v5376;

    // 0x141a67b3f: sub rcx, r9
    rcx = v5407;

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

    // 0x141a67c05: add rax, rsi
    rax = v5620;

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

    // 0x141a67c8d: add r9, r12
    r9 = v4612;

    // 0x141a67ca2: mov r11, qword ptr [rbp - 0x78]
    r11 = v2908;

    // 0x141a67ca6: mov r12, qword ptr [rbp - 0x38]
    r12 = v5514;

    // 0x141a67cae: mov rdi, r8
    rdi = v5569;

    // 0x141a67cb1: sub rdi, r12
    rdi = v5880;

    // 0x141a67cb4: add r12, rcx
    r12 = v5734;

    // 0x141a67cbb: mov r8, rcx
    r8 = v5734;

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

    // 0x141a67d6b: sub rcx, rax
    rcx = v6123;

    // 0x141a67d6e: mov r8, qword ptr [rbp - 0x48]
    r8 = v2874;

    // 0x141a67d7d: mov r13, r9
    r13 = v6064;

    // 0x141a67dab: mov r9, r8
    r9 = v6133;

    // 0x141a67db2: mov rsi, rdx
    rsi = v6214;

    // 0x141a67dcd: mov rax, qword ptr [rbp - 0x128]
    rax = v4612;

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

    // 0x141a67e2b: sub r8, rsi
    r8 = v6310;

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

    // 0x141a680ca: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4612;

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

    // 0x141a681e5: sub rdi, rdx
    rdi = v7656;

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

    // 0x141a68614: add r10d, eax
    r10 = t63;

    // 0x141a6862f: mov rcx, qword ptr [rbp - 0x130]
    rcx = v5462;

    // 0x141a6865a: imul rdx, qword ptr [rbp - 0x10]
    rdx = v9412;

    // 0x141a68667: mov r8, rcx
    r8 = v9450;

    // 0x141a68671: mov rax, qword ptr [rbp - 0xb8]
    rax = v2889;

    // 0x141a6868d: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5976;

    // 0x141a68694: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4612;

    // 0x141a68698: mov rdi, qword ptr [rbp - 0x40]
    rdi = v5823;

    // 0x141a686a3: or rcx, rax
    rcx = v9479;

    // 0x141a686b7: imul rdi, qword ptr [rbp - 0x60]
    rdi = v9526;

    // 0x141a686c1: mov rcx, qword ptr [rbp - 0x1e0]
    rcx = v4656;

    // 0x141a686d0: mov r15, rcx
    r15 = v9558;

    // 0x141a686d9: sub rdi, r8
    rdi = v9548;

    // 0x141a6872a: mov rax, rdx
    rax = v9508;

    // 0x141a68739: mov r14, rdx
    r14 = v9716;

    // 0x141a68751: mov rdx, rcx
    rdx = v9754;

    // 0x141a68800: mov r13, qword ptr [rbp - 0x1f0]
    r13 = v9508;

    // 0x141a68815: mov rbx, qword ptr [rbp - 0x1e0]
    rbx = v4656;

    // 0x141a68852: mov r9, qword ptr [rbp - 0xc8]
    r9 = v9754;

    // 0x141a68881: mov rsi, qword ptr [rbp - 0x250]
    rsi = v10047;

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
    rdx = v10789;

    // 0x141a68a54: mov rdx, rcx
    rdx = v10827;

    // 0x141a68a5e: mov rax, qword ptr [rbp - 0xb8]
    rax = v2889;

    // 0x141a68a7a: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5976;

    // 0x141a68a85: or rcx, rax
    rcx = v10856;

    // 0x141a68a99: imul rsi, qword ptr [rbp - 0x60]
    rsi = v10897;

    // 0x141a68aa1: mov rdi, rsi
    rdi = v10919;

    // 0x141a68aa4: mov rax, qword ptr [rbp - 0xb0]
    rax = v3003;

    // 0x141a68ac9: sub rdi, rdx
    rdi = v10927;

    // 0x141a68ae9: mov r8, rsi
    r8 = v10940;

    // 0x141a68bbe: mov rdx, r13
    rdx = v10326;

    // 0x141a68bd4: mov r13, qword ptr [rbp - 0x1d8]
    r13 = v11016;

    // 0x141a68c0f: mov r9, qword ptr [rbp - 0x118]
    r9 = v5926;

    // 0x141a68c16: lea r9, [r9 + rcx]
    r9 = v11497;

    // 0x141a68c1e: mov r13, qword ptr [rbp - 0x98]
    r13 = v6135;

    // 0x141a68c30: mov rcx, qword ptr [rbp - 0x40]
    rcx = v11104;

    // 0x141a68ca5: mov rcx, qword ptr [rbp - 0x120]
    rcx = v6214;

    // 0x141a68cb0: lea rcx, [rcx + r14]
    rcx = v11701;

    // 0x141a68cb6: mov rdx, qword ptr [rbp - 0x70]
    rdx = v6382;

    // 0x141a68cfb: mov rax, qword ptr [rbp - 0x290]
    rax = v3577;

    // 0x141a68d02: shr rax, 2
    rax = t65;

    // 0x141a68d06: mov eax, eax
    rax = t66;

    // 0x141a68d08: imul rax, rcx
    rax = t67;

    // 0x141a68d0c: mov rsi, qword ptr [rbp - 0x188]
    rsi = v10326;

    // 0x141a68d15: mov rcx, rax
    rcx = v11805;

    // 0x141a68d21: add eax, esi
    rax = t68;

    // 0x141a68d23: mov r10, rcx
    r10 = v11813;

    // 0x141a68d26: mov ecx, eax
    rcx = t68;

    // 0x141a68d2a: sub eax, edx
    rax = t68;

    // 0x141a68d2c: mov edx, r10d
    rdx = t69;

    // 0x141a68d34: and edx, esi
    rdx = t70;

    // 0x141a68d3c: and ecx, esi
    rcx = t71;

    // 0x141a68d44: mov edx, eax
    rdx = t68;

    // 0x141a68d46: and edx, r8d
    rdx = t72;

    // 0x141a68d49: add edx, edx
    rdx = t73;

    // 0x141a68d4b: neg edx
    rdx = t74;

    // 0x141a68d4d: lea esi, [rax + rdx]
    rsi = t75;

    // 0x141a68d50: add esi, 0x536
    rsi = t76;

    // 0x141a68d56: lea edi, [rax + r8]
    rdi = t77;

    // 0x141a68d5a: mov r9d, eax
    r9 = t68;

    // 0x141a68d62: and r9d, edx
    r9 = t78;

    // 0x141a68d65: and edi, edx
    rdi = t79;

    // 0x141a68d67: and esi, edx
    rsi = t80;

    // 0x141a68d69: mov r11d, r10d
    r11 = t81;

    // 0x141a68d6c: shr r11d, 0xd
    r11 = t82;

    // 0x141a68d70: mov eax, r11d
    rax = t82;

    // 0x141a68d73: and eax, edx
    rax = t83;

    // 0x141a68d81: mov eax, r10d
    rax = t84;

    // 0x141a68d84: mov r12, r10
    r12 = v11842;

    // 0x141a68d87: shr eax, 0xc
    rax = t85;

    // 0x141a68da6: seta dl
    rdx = t86;

    // 0x141a68da9: mov rax, qword ptr [rbp - 0x40]
    rax = v11104;

    // 0x141a68dad: add eax, r11d
    rax = t82;

    // 0x141a68db7: add eax, edx
    rax = t87;

    // 0x141a68db9: mov r10d, eax
    r10 = t87;

    // 0x141a68dbc: and r10d, r13d
    r10 = t88;

    // 0x141a68dc6: sub eax, ebx
    rax = t87;

    // 0x141a68dce: setb r10b
    r10 = t89;

    // 0x141a68dd9: mov rcx, qword ptr [rbp - 0x100]
    rcx = v7564;

    // 0x141a68de0: lea rcx, [rcx + r14]
    rcx = v11701;

    // 0x141a68de8: mov r9, qword ptr [rbp - 0x108]
    r9 = v7748;

    // 0x141a68def: mov r14d, dword ptr [rbp - 0x158]
    r14 = t63;

    // 0x141a68dfa: sub eax, r8d
    rax = t87;

    // 0x141a68dfd: mov ecx, eax
    rcx = t87;

    // 0x141a68dff: and ecx, r13d
    rcx = t90;

    // 0x141a68e08: lea r15d, [rax + r10]
    r15 = t91;

    // 0x141a68e0c: add eax, eax
    rax = t92;

    // 0x141a68e0e: and eax, 0x60c
    rax = t93;

    // 0x141a68e19: seta r9b
    r9 = t94;

    // 0x141a68e22: add ecx, r15d
    rcx = t95;

    // 0x141a68e25: mov r14d, ecx
    r14 = t95;

    // 0x141a68e28: sub ecx, r9d
    rcx = t96;

    // 0x141a68e2b: sub ecx, eax
    rcx = t97;

    // 0x141a68e2d: mov ebx, ecx
    rbx = t97;

    // 0x141a68e2f: shl ecx, 0xd
    rcx = t98;

    // 0x141a68e32: or ecx, esi
    rcx = t99;

    // 0x141a68e34: mov rsi, r12
    rsi = v11996;

    // 0x141a68e3e: mov edi, esi
    rdi = t100;

    // 0x141a68e40: shr edi, 0x1a
    rdi = t101;

    // 0x141a68e43: mov r12, rdi
    r12 = v12280;

    // 0x141a68e4d: mov edi, esi
    rdi = t102;

    // 0x141a68e4f: shr edi, 0x19
    rdi = t103;

    // 0x141a68e61: mov rdi, qword ptr [rbp - 0x178]
    rdi = v11396;

    // 0x141a68e68: add edi, r12d
    rdi = t101;

    // 0x141a68e6b: sub dil, sil
    rdi = t104;

    // 0x141a68e6e: and r14d, r13d
    r14 = t105;

    // 0x141a68e71: and ebx, r13d
    rbx = t106;

    // 0x141a68e7a: mov r12d, dword ptr [rbp - 0x98]
    r12 = t88;

    // 0x141a68e89: seta sil
    rsi = t107;

    // 0x141a68e8d: lea r13d, [rdx + r11]
    r13 = t108;

    // 0x141a68e98: sete r13b
    r13 = t109;

    // 0x141a68e9c: and dl, r13b
    rdx = t110;

    // 0x141a68e9f: or dl, sil
    rdx = t111;

    // 0x141a68ea2: add dl, dil
    rdx = t112;

    // 0x141a68eac: sete sil
    rsi = t113;

    // 0x141a68eb0: and r10b, sil
    r10 = t114;

    // 0x141a68ebb: setb sil
    rsi = t115;

    // 0x141a68ebf: or sil, r10b
    rsi = t116;

    // 0x141a68eca: seta dil
    rdi = t117;

    // 0x141a68ee5: sub dl, r8b
    rdx = t112;

    // 0x141a68ee8: lea edi, [rdx + rdx]
    rdi = t118;

    // 0x141a68eeb: and dil, 0x30
    rdi = t119;

    // 0x141a68eef: mov ebx, r9d
    rbx = t120;

    // 0x141a68ef2: or bx, ax
    rbx = t121;

    // 0x141a68ef5: sete al
    rax = t122;

    // 0x141a68ef8: and r9b, al
    r9 = t123;

    // 0x141a68f07: mov rax, qword ptr [rbp - 0x160]
    rax = v9450;

    // 0x141a68f0e: lea rax, [rax + r8]
    rax = v12545;

    // 0x141a68f12: seta bl
    rbx = t124;

    // 0x141a68f15: mov r10, qword ptr [rbp - 0x168]
    r10 = v9597;

    // 0x141a68f24: or bl, r9b
    rbx = t125;

    // 0x141a68f27: or bl, dil
    rbx = t126;

    // 0x141a68f2a: add dl, sil
    rdx = t127;

    // 0x141a68f2d: sub dl, bl
    rdx = t128;

    // 0x141a68f2f: add dl, 0x38
    rdx = t129;

    // 0x141a68f32: movzx eax, dl
    rax = t130;

    // 0x141a68f35: shl eax, 0x1a
    rax = t131;

    // 0x141a68f3d: and ecx, edx
    rcx = t132;

    // 0x141a68f3f: or ecx, eax
    rcx = t133;

    // 0x141a68f44: sub ecx, eax
    rcx = t134;

    // 0x141a68f4c: mov rax, qword ptr [rbp - 0x90]
    rax = v10827;

    // 0x141a68f53: add rax, r8
    rax = v12545;

    // 0x141a68f56: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v10981;

    // 0x141a68f60: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4534;

    // 0x141a68f67: mov rax, rdx
    rax = v12674;

    // 0x141a68f6a: shr rax, 0x21
    rax = t135;

    // 0x141a68f6e: lea rcx, [rdx + 0x50]
    rcx = t136;

    // 0x141a68f7c: and rcx, rbx
    rcx = t137;

    // 0x141a68f83: adc eax, 0
    rax = t138;

    // 0x141a68f86: shl rax, 0x21
    rax = t139;

    // 0x141a68f91: sub rcx, r13
    rcx = t140;

    // 0x141a68f94: add rcx, rax
    rcx = t141;

    // 0x141a68f97: mov r15, qword ptr [rbp - 0x198]
    r15 = v4071;

    // 0x141a68f9e: imul rcx, r15
    rcx = v12730;

    // 0x141a68fa2: mov r9, r8
    r9 = v12545;

    // 0x141a68fa8: mov rax, r9
    rax = v12746;

    // 0x141a68fab: sub rax, rcx
    rax = t142;

    // 0x141a68fae: add rcx, r13
    rcx = t143;

    // 0x141a68fb1: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3180;

    // 0x141a68fb8: imul rax, rsi
    rax = v12756;

    // 0x141a68fc0: mov rcx, rdx
    rcx = v12674;

    // 0x141a68fc3: sub rcx, r13
    rcx = t144;

    // 0x141a68fc6: imul rcx, r15
    rcx = v12782;

    // 0x141a68fca: sub r9, rcx
    r9 = t145;

    // 0x141a68fcd: mov r10, rcx
    r10 = v12790;

    // 0x141a68fd0: imul r9, rsi
    r9 = v12794;

    // 0x141a68fe5: mov r14, qword ptr [rbp - 0xc0]
    r14 = v2805;

    // 0x141a68fef: mov r11, qword ptr [rbp - 0x130]
    r11 = v5462;

    // 0x141a68ff6: mov rdx, r11
    rdx = v12830;

    // 0x141a69021: sub rdx, rsi
    rdx = v12865;

    // 0x141a69031: mov r9, qword ptr [rbp - 0x138]
    r9 = v5482;

    // 0x141a6903b: add rcx, rsi
    rcx = v12893;

    // 0x141a6904b: imul rdi, r15
    rdi = v12883;

    // 0x141a69052: add r10, r13
    r10 = t146;

    // 0x141a69068: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v2889;

    // 0x141a69073: mov r10, rbx
    r10 = v12687;

    // 0x141a6907d: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5976;

    // 0x141a69088: or rdx, rcx
    rdx = v12977;

    // 0x141a69091: mov rdi, qword ptr [rbp - 0x60]
    rdi = v4930;

    // 0x141a69095: imul r13, rdi
    r13 = v13016;

    // 0x141a690d3: sub r13, rsi
    r13 = v13038;

    // 0x141a690d6: mov r8, qword ptr [rbp - 0x48]
    r8 = v2874;

    // 0x141a69127: mov rcx, rbx
    rcx = v13184;

    // 0x141a6913a: imul rdx, r15
    rdx = v13214;

    // 0x141a69172: add rax, rsi
    rax = v13271;

    // 0x141a69189: mov rcx, r11
    rcx = v12830;

    // 0x141a691ac: imul rdx, rdi
    rdx = v13323;

    // 0x141a691ba: mov rcx, qword ptr [rbp - 0x1f0]
    rcx = v9508;

    // 0x141a691cb: mov rdi, rcx
    rdi = v13372;

    // 0x141a691ce: mov rdx, qword ptr [rbp - 0x1b0]
    rdx = v4821;

    // 0x141a691d9: mov rsi, qword ptr [rbp - 0x190]
    rsi = v7407;

    // 0x141a691ee: mov r14, qword ptr [rbp - 0x1e0]
    r14 = v4656;

    // 0x141a691f5: mov r8, qword ptr [rbp - 0x188]
    r8 = v10326;

    // 0x141a69230: mov r15, r8
    r15 = v13453;

    // 0x141a69265: mov rcx, qword ptr [rbp - 0x258]
    rcx = v8795;

    // 0x141a69277: mov rsi, qword ptr [rbp - 0x180]
    rsi = v11996;

    // 0x141a6927e: lea ecx, [rax + rsi]
    rcx = t147;

    // 0x141a69281: sub ecx, edx
    rcx = t147;

    // 0x141a6928f: mov edx, ecx
    rdx = t147;

    // 0x141a69291: sub edx, eax
    rdx = t147;

    // 0x141a69293: mov r9d, edx
    r9 = t147;

    // 0x141a69296: and edx, 0x729
    rdx = t148;

    // 0x141a6929c: add edx, edx
    rdx = t149;

    // 0x141a692a0: lea esi, [rcx + rax]
    rsi = t147;

    // 0x141a692a3: add esi, 0x1729
    rsi = t150;

    // 0x141a692a9: mov r14d, esi
    r14 = t150;

    // 0x141a692ac: sub esi, edx
    rsi = t151;

    // 0x141a692ba: mov rax, qword ptr [rbp - 0x120]
    rax = v13353;

    // 0x141a692d4: mov r8, qword ptr [rbp - 0x30]
    r8 = v13465;

    // 0x141a692e2: mov r11, qword ptr [rbp - 0xa8]
    r11 = v13505;

    // 0x141a692f8: mov r11, qword ptr [rbp - 0xa0]
    r11 = v13578;

    // 0x141a6932e: and ecx, eax
    rcx = t152;

    // 0x141a6934a: and r9d, eax
    r9 = t153;

    // 0x141a69354: and r14d, eax
    r14 = t154;

    // 0x141a6935e: and esi, eax
    rsi = t155;

    // 0x141a69366: mov rsi, qword ptr [rbp - 0x1e8]
    rsi = v9716;

    // 0x141a69373: mov rax, qword ptr [rbp - 0x268]
    rax = v6522;

    // 0x141a6937a: mov r13, qword ptr [rbp - 0x28]
    r13 = v7892;

    // 0x141a6938c: mov r15, rsi
    r15 = v14077;

    // 0x141a693a7: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v9754;

    // 0x141a693ae: mov rsi, qword ptr [rbp - 0x40]
    rsi = v11104;

    // 0x141a693e1: mov r12, qword ptr [rbp - 0xa8]
    r12 = v13868;

    // 0x141a69423: mov r10, rsi
    r10 = v14351;

    // 0x141a69428: mov r8, qword ptr [rbp - 0xa0]
    r8 = v13897;

    // 0x141a69443: mov r11, r8
    r11 = v14362;

    // 0x141a6944e: mov rsi, qword ptr [rbp - 0x158]
    rsi = v12804;

    // 0x141a69455: mov r15, qword ptr [rbp - 0x88]
    r15 = v12931;

    // 0x141a6946e: mov rbx, qword ptr [rbp - 0x10]
    rbx = v14221;

    // 0x141a69493: mov r12, rdi
    r12 = v14486;

    // 0x141a694b7: mov rsi, qword ptr [rbp - 0x100]
    rsi = v13931;

    // 0x141a694f2: mov r13, rbx
    r13 = v14443;

    // 0x141a69500: mov r10, rdx
    r10 = v14313;

    // 0x141a6950f: mov rcx, qword ptr [rbp - 0x38]
    rcx = v14398;

    // 0x141a6956c: mov rsi, qword ptr [rbp - 0x2b8]
    rsi = v13961;

    // 0x141a6957e: mov rax, qword ptr [rbp - 0x40]
    rax = v11104;

    // 0x141a69588: mov rdx, qword ptr [rbp - 0x100]
    rdx = v13931;

    // 0x141a695a4: mov r8, qword ptr [rbp - 0xf0]
    r8 = v14353;

    // 0x141a695bb: mov r9, rcx
    r9 = v14674;

    // 0x141a695c3: mov r15, qword ptr [rbp - 0x88]
    r15 = v14585;

    // 0x141a695db: mov r11, r10
    r11 = v14946;

    // 0x141a69604: mov ecx, dword ptr [rbp - 0x168]
    rcx = t152;

    // 0x141a69611: seta al
    rax = t156;

    // 0x141a69635: mov rbx, rsi
    rbx = v15063;

    // 0x141a69638: mov rdx, qword ptr [rbp - 0x110]
    rdx = v14185;

    // 0x141a69643: mov r12, r13
    r12 = v14623;

    // 0x141a6965e: mov r10, qword ptr [rbp - 0xe8]
    r10 = v14493;

    // 0x141a69673: mov r9, qword ptr [rbp - 0xe0]
    r9 = v14699;

    // 0x141a6967f: mov r13, qword ptr [rbp - 0x70]
    r13 = v14805;

    // 0x141a696ba: mov r11, qword ptr [rbp - 0x2c0]
    r11 = v11967;

    // 0x141a696c1: add r11d, dword ptr [rbp - 0x1a0]
    r11 = t82;

    // 0x141a696c8: add r11d, edx
    r11 = t82;

    // 0x141a696cb: add r11d, r12d
    r11 = t82;

    // 0x141a696d5: sub r11d, r8d
    r11 = t82;

    // 0x141a696d8: add r11d, r14d
    r11 = t82;

    // 0x141a696db: sub r11d, dword ptr [rbp - 0xf0]
    r11 = t82;

    // 0x141a696e2: sub r11d, dword ptr [rbp - 0x90]
    r11 = t82;

    // 0x141a696ef: add r11d, edi
    r11 = t82;

    // 0x141a696f2: mov r15, qword ptr [rbp - 0x38]
    r15 = v14398;

    // 0x141a696f6: sub r11d, r15d
    r11 = t82;

    // 0x141a696f9: sub r11d, r10d
    r11 = t82;

    // 0x141a696fc: add r11d, esi
    r11 = t82;

    // 0x141a69702: mov rsi, qword ptr [rbp - 0x88]
    rsi = v14585;

    // 0x141a69709: sub r11d, esi
    r11 = t82;

    // 0x141a6970c: sub r11d, r9d
    r11 = t82;

    // 0x141a69715: add r11d, eax
    r11 = t82;

    // 0x141a69718: sub r11d, r13d
    r11 = t82;

    // 0x141a6971b: mov r9, qword ptr [rbp - 0x2b0]
    r9 = v14946;

    // 0x141a69722: sub r11d, r9d
    r11 = t82;

    // 0x141a69725: add r11d, dword ptr [rbp - 0xa8]
    r11 = t157;

    // 0x141a69733: sub r11d, r10d
    r11 = t157;

    // 0x141a69736: sub r11d, ebx
    r11 = t157;

    // 0x141a69739: mov ebx, r11d
    rbx = t157;

    // 0x141a69742: and ebx, r12d
    rbx = t158;

    // 0x141a6974d: mov r12, qword ptr [rbp - 0x160]
    r12 = v14027;

    // 0x141a6979e: mov rax, qword ptr [rbp - 0x170]
    rax = v14008;

    // 0x141a697f4: sub r11d, edi
    r11 = t157;

    // 0x141a697f7: mov eax, r11d
    rax = t157;

    // 0x141a697fa: and eax, esi
    rax = t159;

    // 0x141a69808: mov rsi, qword ptr [rbp - 0x160]
    rsi = v14027;

    // 0x141a6980f: mov edi, dword ptr [rbp - 0x21c]
    rdi = t154;

    // 0x141a69818: mov r8d, r11d
    r8 = t157;

    // 0x141a6981b: adc r8w, 0
    r8 = t160;

    // 0x141a69822: mov ebx, dword ptr [rbp - 0x220]
    rbx = t155;

    // 0x141a6982b: seta al
    rax = t161;

    // 0x141a69834: shr esi, 0xc
    rsi = t162;

    // 0x141a69837: lea edi, [rsi + r11*2]
    rdi = t163;

    // 0x141a6983b: and edi, 0x1ad7
    rdi = t164;

    // 0x141a69847: add r8d, 0x1d6b
    r8 = t165;

    // 0x141a6984e: mov esi, r8d
    rsi = t165;

    // 0x141a69851: sub r8d, eax
    r8 = t166;

    // 0x141a69854: sub r8d, edi
    r8 = t167;

    // 0x141a69857: mov edi, r8d
    rdi = t167;

    // 0x141a6985a: shl r8d, 0xd
    r8 = t168;

    // 0x141a6985e: or r8d, ebx
    r8 = t169;

    // 0x141a69868: mov r13, qword ptr [rbp - 0x58]
    r13 = v8222;

    // 0x141a6986c: mov r10, qword ptr [rbp - 0x250]
    r10 = v10047;

    // 0x141a6988e: and esi, r15d
    rsi = t170;

    // 0x141a69897: and edi, r15d
    rdi = t171;

    // 0x141a698a0: mov r8, qword ptr [rbp - 0x1e8]
    r8 = v14077;

    // 0x141a698a7: mov rdx, qword ptr [rbp - 0x30]
    rdx = v14144;

    // 0x141a698b1: mov rsi, qword ptr [rbp - 0x1a8]
    rsi = v10069;

    // 0x141a698cd: mov r14, r8
    r14 = v15920;

    // 0x141a698d0: seta bl
    rbx = t172;

    // 0x141a698d3: mov rdi, qword ptr [rbp - 0x1f8]
    rdi = v6500;

    // 0x141a698fe: seta bl
    rbx = t172;

    // 0x141a69901: mov r9, qword ptr [rbp - 0x10]
    r9 = v14221;

    // 0x141a69905: mov rsi, qword ptr [rbp - 0x2d0]
    rsi = v14292;

    // 0x141a6992b: seta bl
    rbx = t172;

    // 0x141a6994d: mov rdi, qword ptr [rbp - 0x268]
    rdi = v6522;

    // 0x141a6995f: sete bl
    rbx = t173;

    // 0x141a69973: seta bl
    rbx = t172;

    // 0x141a69976: or bl, sil
    rbx = t172;

    // 0x141a69986: sete bl
    rbx = t173;

    // 0x141a69989: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v14353;

    // 0x141a69997: seta bl
    rbx = t172;

    // 0x141a6999a: or bl, sil
    rbx = t172;

    // 0x141a699a6: mov r11, qword ptr [rbp - 0x310]
    r11 = v6784;

    // 0x141a699cd: mov rsi, qword ptr [rbp - 0x40]
    rsi = v11104;

    // 0x141a69a1b: mov r13, qword ptr [rbp - 0x58]
    r13 = v8222;

    // 0x141a69a29: mov rdx, r10
    rdx = v15849;

    // 0x141a69a32: mov rdi, qword ptr [rbp - 0x30]
    rdi = v15994;

    // 0x141a69a39: mov r12, qword ptr [rbp - 0x10]
    r12 = v16052;

    // 0x141a69a62: mov r11, qword ptr [rbp - 0x38]
    r11 = v14398;

    // 0x141a69a70: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v9754;

    // 0x141a69ab8: mov r15, qword ptr [rbp - 0x318]
    r15 = v6806;

    // 0x141a69b0e: mov rdx, qword ptr [rbp - 0x88]
    rdx = v14585;

    // 0x141a69b7e: mov r8, qword ptr [rbp - 0x10]
    r8 = v16052;

    // 0x141a69ba1: mov r9, qword ptr [rbp - 0x38]
    r9 = v16487;

    // 0x141a69bbd: mov r12, qword ptr [rbp - 0x70]
    r12 = v14805;

    // 0x141a69bcc: mov eax, dword ptr [rbp - 0x100]
    rax = t158;

    // 0x141a69bd9: seta al
    rax = t174;

    // 0x141a69bdc: mov esi, dword ptr [rbp - 0xa8]
    rsi = t175;

    // 0x141a69be2: mov rcx, qword ptr [rbp - 0x110]
    rcx = v15600;

    // 0x141a69be9: add ecx, esi
    rcx = t175;

    // 0x141a69bf1: sete cl
    rcx = t176;

    // 0x141a69bf4: and sil, cl
    rsi = t177;

    // 0x141a69bf7: or sil, al
    rsi = t178;

    // 0x141a69c0d: mov rax, qword ptr [rbp - 0x2e0]
    rax = v12950;

    // 0x141a69c18: lea rcx, [rax + rcx]
    rcx = v17053;

    // 0x141a69c20: mov rdx, qword ptr [rbp - 0x2e8]
    rdx = v13103;

    // 0x141a69c27: mov rdi, qword ptr [rbp - 0x2d8]
    rdi = v13283;

    // 0x141a69c46: mov r10, qword ptr [rbp - 0x1a8]
    r10 = v15937;

    // 0x141a69c4d: mov rbx, qword ptr [rbp - 0x30]
    rbx = v15994;

    // 0x141a69c55: mov rcx, r8
    rcx = v16840;

    // 0x141a69c87: mov r14, qword ptr [rbp - 0x88]
    r14 = v16722;

    // 0x141a69cb2: mov r12, qword ptr [rbp - 0x2c8]
    r12 = v12280;

    // 0x141a69cb9: add r12b, byte ptr [rbp - 0x260]
    r12 = t179;

    // 0x141a69cc0: add r12b, r10b
    r12 = t179;

    // 0x141a69cc3: add r12b, bl
    r12 = t179;

    // 0x141a69cc6: add r12b, cl
    r12 = t179;

    // 0x141a69cc9: sub r12b, dil
    r12 = t179;

    // 0x141a69ccf: add r12b, bl
    r12 = t179;

    // 0x141a69cd5: sub r12b, dl
    r12 = t179;

    // 0x141a69cd8: sub r12b, r11b
    r12 = t179;

    // 0x141a69cdb: add r12b, r15b
    r12 = t179;

    // 0x141a69cde: mov r11, qword ptr [rbp - 0x38]
    r11 = v16487;

    // 0x141a69ce2: sub r12b, r11b
    r12 = t179;

    // 0x141a69ce5: sub r12b, r9b
    r12 = t179;

    // 0x141a69ce8: add r12b, r8b
    r12 = t179;

    // 0x141a69ceb: sub r12b, r14b
    r12 = t179;

    // 0x141a69cee: sub r12b, sil
    r12 = t179;

    // 0x141a69cf7: add r12b, sil
    r12 = t179;

    // 0x141a69cfa: mov rcx, qword ptr [rbp - 0x70]
    rcx = v16968;

    // 0x141a69cfe: sub r12b, cl
    r12 = t179;

    // 0x141a69d01: sub r12b, r13b
    r12 = t179;

    // 0x141a69d04: add r12b, byte ptr [rbp - 0xa8]
    r12 = t180;

    // 0x141a69d19: sub r12b, dil
    r12 = t180;

    // 0x141a69d1c: sub r12b, al
    r12 = t180;

    // 0x141a69d1f: mov r13d, dword ptr [rbp - 0x150]
    r13 = t159;

    // 0x141a69dab: mov esi, dword ptr [rbp - 0x170]
    rsi = t181;

    // 0x141a69db1: mov eax, dword ptr [rbp - 0x160]
    rax = t164;

    // 0x141a69db7: add eax, esi
    rax = t182;

    // 0x141a69db9: neg eax
    rax = t183;

    // 0x141a69dc0: sete al
    rax = t184;

    // 0x141a69dc3: and sil, al
    rsi = t185;

    // 0x141a69dc6: mov edi, dword ptr [rbp - 0x178]
    rdi = t170;

    // 0x141a69dd3: seta al
    rax = t186;

    // 0x141a69dd6: or al, sil
    rax = t187;

    // 0x141a69dd9: sub r12b, cl
    r12 = t180;

    // 0x141a69ddc: sub r12b, dl
    r12 = t180;

    // 0x141a69ddf: mov esi, r13d
    rsi = t159;

    // 0x141a69de2: mov ecx, r13d
    rcx = t159;

    // 0x141a69de5: shr ecx, 0xc
    rcx = t188;

    // 0x141a69de8: lea edx, [r12 + r12]
    rdx = t189;

    // 0x141a69dec: or cl, dl
    rcx = t190;

    // 0x141a69dee: and cl, 0x1b
    rcx = t191;

    // 0x141a69df1: add cl, al
    rcx = t192;

    // 0x141a69df6: adc r12b, 0
    r12 = t193;

    // 0x141a69dfa: sub r12b, cl
    r12 = t194;

    // 0x141a69e02: mov edx, dword ptr [rbp - 0x144]
    rdx = t169;

    // 0x141a69e08: and edx, eax
    rdx = t195;

    // 0x141a69e0a: add r12b, 0xd
    r12 = t196;

    // 0x141a69e0e: movzx eax, r12b
    rax = t197;

    // 0x141a69e12: shl eax, 0x1a
    rax = t198;

    // 0x141a69e15: or edx, eax
    rdx = t199;

    // 0x141a69e17: mov rax, qword ptr [rbp - 0x120]
    rax = v13819;

    // 0x141a69e2f: mov r13, qword ptr [rbp - 0xc0]
    r13 = v2805;

    // 0x141a69e39: mov rdx, qword ptr [rbp - 0x130]
    rdx = v5462;

    // 0x141a69e64: imul rax, qword ptr [rbp - 0x60]
    rax = v17870;

    // 0x141a69e73: mov r10, qword ptr [rbp - 0xb8]
    r10 = v2889;

    // 0x141a69e7a: mov rsi, r10
    rsi = v17902;

    // 0x141a69e7d: xor rsi, rdx
    rsi = v17900;

    // 0x141a69e84: mov rcx, rsi
    rcx = v17913;

    // 0x141a69e8b: mov rdi, rsi
    rdi = v17913;

    // 0x141a69eb4: mov r9, qword ptr [rbp - 0x330]
    r9 = v3356;

    // 0x141a69ebb: mov rdx, r9
    rdx = v17981;

    // 0x141a69ebe: xor rdx, rax
    rdx = v17979;

    // 0x141a69ec5: mov rcx, rdx
    rcx = v17992;

    // 0x141a69ecc: mov rsi, rdx
    rsi = v17992;

    // 0x141a69ee4: mov r8, rsi
    r8 = v18032;

    // 0x141a69f06: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2908;

    // 0x141a69f1d: sub rdx, rax
    rdx = v18088;

    // 0x141a69f24: add rdx, rax
    rdx = v18062;

    // 0x141a69f27: mov rcx, r8
    rcx = v18039;

    // 0x141a69f2a: sub rcx, rdx
    rcx = v18110;

    // 0x141a69f3a: mov r8, qword ptr [rbp - 0x1b8]
    r8 = v3692;

    // 0x141a69f4b: mov r11, rsi
    r11 = v18068;

    // 0x141a69f58: xor r9, rdi
    r9 = v18152;

    // 0x141a69f5f: mov rcx, r9
    rcx = v18161;

    // 0x141a69f66: mov rsi, r9
    rsi = v18161;

    // 0x141a69f70: mov rbx, qword ptr [rbp - 0x198]
    rbx = v4071;

    // 0x141a69f93: add rax, rdx
    rax = v18102;

    // 0x141a69f96: sub rsi, rax
    rsi = v18221;

    // 0x141a69fa3: mov r8, r10
    r8 = v17902;

    // 0x141a69fa6: xor r8, rdi
    r8 = v18248;

    // 0x141a69fad: mov rcx, r8
    rcx = v18259;

    // 0x141a69fb4: mov r10, r8
    r10 = v18259;

    // 0x141a69fd9: sub r9, rax
    r9 = v18302;

    // 0x141a69fdc: sub r9, rdx
    r9 = v18304;

    // 0x141a69ff4: mov r15, qword ptr [rbp - 0x48]
    r15 = v2874;

    // 0x141a6a006: mov rcx, r10
    rcx = v18331;

    // 0x141a6a009: sub rcx, rax
    rcx = v18377;

    // 0x141a6a00c: sub rcx, rdx
    rcx = v18379;

    // 0x141a6a00f: sub rcx, r9
    rcx = v18387;

    // 0x141a6a01f: mov r11, qword ptr [rbp - 0x1f0]
    r11 = v9508;

    // 0x141a6a026: mov rsi, r11
    rsi = v18413;

    // 0x141a6a033: xor rsi, rdi
    rsi = v18417;

    // 0x141a6a03a: mov rcx, rsi
    rcx = v18426;

    // 0x141a6a041: mov r14, rsi
    r14 = v18426;

    // 0x141a6a04e: mov r8, r11
    r8 = v18413;

    // 0x141a6a05b: xor r8, r10
    r8 = v18464;

    // 0x141a6a062: mov rcx, r8
    rcx = v18473;

    // 0x141a6a069: mov rsi, r8
    rsi = v18473;

    // 0x141a6a081: mov rdi, r11
    rdi = v18413;

    // 0x141a6a08e: xor rdi, r8
    rdi = v18526;

    // 0x141a6a095: mov rcx, rdi
    rcx = v18535;

    // 0x141a6a09c: mov r10, rdi
    r10 = v18535;

    // 0x141a6a0ca: mov r8, r15
    r8 = v18351;

    // 0x141a6a0e7: mov rdi, qword ptr [rbp - 0x60]
    rdi = v4930;

    // 0x141a6a0f2: mov r12, rdi
    r12 = v18643;

    // 0x141a6a103: mov rdi, r11
    rdi = v18413;

    // 0x141a6a110: xor rdi, r8
    rdi = v18685;

    // 0x141a6a117: mov rcx, rdi
    rcx = v18694;

    // 0x141a6a11e: mov r10, rdi
    r10 = v18694;

    // 0x141a6a145: mov r15, rdi
    r15 = v18758;

    // 0x141a6a148: mov rdi, r11
    rdi = v18413;

    // 0x141a6a155: xor rdi, r8
    rdi = v18764;

    // 0x141a6a15c: mov rcx, rdi
    rcx = v18773;

    // 0x141a6a163: mov r10, rdi
    r10 = v18773;

    // 0x141a6a17e: sub r10, rax
    r10 = v18822;

    // 0x141a6a181: sub r10, rdx
    r10 = v18829;

    // 0x141a6a184: sub r10, r9
    r10 = v18837;

    // 0x141a6a187: sub r10, rbx
    r10 = v18845;

    // 0x141a6a197: add rax, qword ptr [rbp - 0x2a0]
    rax = v4456;

    // 0x141a6a19e: add rax, rdx
    rax = v18871;

    // 0x141a6a1a1: add rax, r9
    rax = v18879;

    // 0x141a6a1a4: add rax, rbx
    rax = v18887;

    // 0x141a6a1bc: add rdx, rcx
    rdx = v18905;

    // 0x141a6a1c3: mov rax, qword ptr [rbp - 0x208]
    rax = v3950;

    // 0x141a6a1ca: or rax, qword ptr [rbp - 0x288]
    rax = v2938;

    // 0x141a6a1d1: or rax, qword ptr [rbp - 0x368]
    rax = v18949;

    // 0x141a6a1d8: or rax, qword ptr [rbp - 0x360]
    rax = v18956;

    // 0x141a6a1df: mov rcx, qword ptr [rbp - 0x350]
    rcx = v4469;

    // 0x141a6a1e6: mov rdx, qword ptr [rbp - 0x2f0]
    rdx = v14415;

    // 0x141a6a1ed: sub rcx, rdx
    rcx = t200;

    // 0x141a6a1f0: mov rsi, r12
    rsi = v18654;

    // 0x141a6a1f3: or rsi, qword ptr [rbp - 0x78]
    rsi = v18360;

    // 0x141a6a1fb: or rax, rsi
    rax = v18963;

    // 0x141a6a1fe: or rax, r15
    rax = v19002;

    // 0x141a6a201: imul rax, rcx
    rax = v18974;

    // 0x141a6a205: add rax, rdx
    rax = t201;

    // 0x141a6a20f: mov rax, r11
    rax = v18413;

    // 0x141a6a214: mov r11, qword ptr [rbp - 0x190]
    r11 = v7407;

    // 0x141a6a21e: add rcx, rcx
    rcx = v19045;

    // 0x141a6a221: mov rsi, rax
    rsi = v19039;

    // 0x141a6a224: mov r9, rax
    r9 = v19039;

    // 0x141a6a227: sub rsi, rcx
    rsi = v19060;

    // 0x141a6a22a: mov r14, qword ptr [rbp - 0x1e0]
    r14 = v4656;

    // 0x141a6a231: mov rax, r14
    rax = v19072;

    // 0x141a6a234: mov r10, qword ptr [rbp - 0x1b0]
    r10 = v4821;

    // 0x141a6a23b: add rax, r10
    rax = v19076;

    // 0x141a6a23e: mov r8, qword ptr [rbp - 0x128]
    r8 = v6336;

    // 0x141a6a245: add rax, r8
    rax = v19086;

    // 0x141a6a248: add rax, r11
    rax = v19043;

    // 0x141a6a24b: add rax, rsi
    rax = v19064;

    // 0x141a6a252: mov rdx, qword ptr [rbp - 0x188]
    rdx = v10326;

    // 0x141a6a25f: mov r15, rdx
    r15 = v19114;

    // 0x141a6a273: add rsi, rsi
    rsi = v19155;

    // 0x141a6a280: mov rcx, r10
    rcx = v19076;

    // 0x141a6a285: add rdi, rdi
    rdi = v19192;

    // 0x141a6a28f: add rax, r15
    rax = v19125;

    // 0x141a6a292: mov r8, qword ptr [rbp - 0x270]
    r8 = v7784;

    // 0x141a6a299: mov ecx, r8d
    rcx = t202;

    // 0x141a6a29c: add rcx, rax
    rcx = v19241;

    // 0x141a6a29f: add rdx, rdx
    rdx = v19223;

    // 0x141a6a2ab: sub rcx, rsi
    rcx = v19243;

    // 0x141a6a2ae: sub rcx, rdi
    rcx = v19290;

    // 0x141a6a2b1: sub rcx, rdx
    rcx = v19298;

    // 0x141a6a2b4: add rax, rax
    rax = v19283;

    // 0x141a6a2b7: sub rcx, rax
    rcx = v19306;

    // 0x141a6a2ba: mov rdx, qword ptr [rbp - 0x1d8]
    rdx = v11016;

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
    r15 = v19043;

    // 0x141a6a328: mov r11, qword ptr [rbp - 0x258]
    r11 = v8795;

    // 0x141a6a32f: add r15, r11
    r15 = v19450;

    // 0x141a6a332: mov rcx, qword ptr [rbp - 0x320]
    rcx = v8624;

    // 0x141a6a339: add rcx, rcx
    rcx = v19460;

    // 0x141a6a33c: mov rdi, r15
    rdi = v19452;

    // 0x141a6a33f: sub rdi, rcx
    rdi = v19470;

    // 0x141a6a353: add rcx, rcx
    rcx = v19497;

    // 0x141a6a35c: lea rbx, [rdi + r9]
    rbx = v19512;

    // 0x141a6a367: mov rsi, rbx
    rsi = v19516;

    // 0x141a6a36a: sub rbx, rcx
    rbx = v19516;

    // 0x141a6a372: mov rax, qword ptr [rbp - 0x288]
    rax = v2938;

    // 0x141a6a388: mov r13, qword ptr [rbp - 0x1b8]
    r13 = v18132;

    // 0x141a6a38f: or r13, rax
    r13 = v19549;

    // 0x141a6a392: lea r14, [rdx + r10]
    r14 = t218;

    // 0x141a6a396: mov rcx, r14
    rcx = v19576;

    // 0x141a6a399: imul rcx, r13
    rcx = v19578;

    // 0x141a6a39d: sub rdx, rcx
    rdx = t219;

    // 0x141a6a3a0: mov r10, qword ptr [rbp - 0x2f8]
    r10 = v13184;

    // 0x141a6a3a7: add r10, rdx
    r10 = t220;

    // 0x141a6a3b2: add rcx, r10
    rcx = v19580;

    // 0x141a6a3b5: add r8, rcx
    r8 = t221;

    // 0x141a6a3eb: or r9, rbx
    r9 = v19655;

    // 0x141a6a3fc: mov rsi, qword ptr [rbp - 0x278]
    rsi = v4482;

    // 0x141a6a403: imul rsi, rax
    rsi = t222;

    // 0x141a6a407: add r9, rdx
    r9 = t223;

    // 0x141a6a40a: add rsi, rdx
    rsi = t224;

    // 0x141a6a40d: sub r9, r10
    r9 = v19737;

    // 0x141a6a410: sub rsi, r10
    rsi = v19745;

    // 0x141a6a413: sub r14, rcx
    r14 = t225;

    // 0x141a6a416: mov r15, qword ptr [rbp - 0x78]
    r15 = v18360;

    // 0x141a6a41e: add r8, r9
    r8 = v19614;

    // 0x141a6a421: sub rsi, r9
    rsi = v19761;

    // 0x141a6a424: sub r14, r9
    r14 = v19769;

    // 0x141a6a427: mov r12, qword ptr [rbp - 0x60]
    r12 = v18643;

    // 0x141a6a42f: add r8, rsi
    r8 = v19783;

    // 0x141a6a432: sub r14, rsi
    r14 = v19799;

    // 0x141a6a435: mov rsi, qword ptr [rbp - 0x48]
    rsi = v18804;

    // 0x141a6a43d: mov r10, qword ptr [rbp - 0xc0]
    r10 = v2805;

    // 0x141a6a44d: mov rdx, qword ptr [rbp - 0x290]
    rdx = v3577;

    // 0x141a6a454: mov rax, rdx
    rax = v19854;

    // 0x141a6a457: shr rax, cl
    rax = t226;

    // 0x141a6a45a: add r14, r8
    r14 = v19813;

    // 0x141a6a46b: imul rcx, rax
    rcx = t227;

    // 0x141a6a46f: mov rax, rdx
    rax = v19854;

    // 0x141a6a472: sub rcx, rdx
    rcx = t228;

    // 0x141a6a479: imul r8, rdx
    r8 = t229;

    // 0x141a6a47d: sub r8, rcx
    r8 = v19895;

    // 0x141a6a484: add r8, rcx
    r8 = v19891;

    // 0x141a6a487: add rax, r8
    rax = v19881;

    // 0x141a6a491: add r8, rax
    r8 = v19919;

    // 0x141a6a494: mov eax, dword ptr [rbp - 0x180]
    rax = t230;

    // 0x141a6a49a: mov r11, qword ptr [rbp - 0x188]
    r11 = v10326;

    // 0x141a6a4a1: add rax, r11
    rax = v19948;

    // 0x141a6a4a4: mov rcx, qword ptr [rbp - 0x308]
    rcx = v11815;

    // 0x141a6a4ab: add rcx, rcx
    rcx = v19960;

    // 0x141a6a4ae: mov rdx, rax
    rdx = v19952;

    // 0x141a6a4b1: sub rdx, rcx
    rdx = v19970;

    // 0x141a6a4c3: and edi, edx
    rdi = t231;

    // 0x141a6a4c5: add rdi, rdi
    rdi = t232;

    // 0x141a6a4c8: mov rsi, rdx
    rsi = v19972;

    // 0x141a6a4d0: add rdx, rcx
    rdx = t233;

    // 0x141a6a4d3: mov rcx, rdx
    rcx = v20017;

    // 0x141a6a4d6: sub rcx, rdi
    rcx = t234;

    // 0x141a6a4e3: and rsi, r10
    rsi = t235;

    // 0x141a6a4e6: mov rdi, rdx
    rdi = v20017;

    // 0x141a6a4e9: and rdi, r10
    rdi = t236;

    // 0x141a6a4ec: shr rdx, 1
    rdx = t237;

    // 0x141a6a4f8: setb r9b
    r9 = t238;

    // 0x141a6a4fc: and rcx, r10
    rcx = t239;

    // 0x141a6a504: seta dl
    rdx = t240;

    // 0x141a6a50b: mov r10, qword ptr [rbp - 0x18]
    r10 = v18602;

    // 0x141a6a519: adc r9d, 0
    r9 = t241;

    // 0x141a6a520: sbb r9d, edx
    r9 = t242;

    // 0x141a6a523: shl r9, 0x21
    r9 = t243;

    // 0x141a6a527: or r9, rcx
    r9 = t244;

    // 0x141a6a538: imul rax, r9
    rax = t245;

    // 0x141a6a53c: mov rdx, qword ptr [rbp - 0x370]
    rdx = v4495;

    // 0x141a6a543: sub rax, rdx
    rax = t246;

    // 0x141a6a54a: imul rcx, rdx
    rcx = t247;

    // 0x141a6a54e: sub rcx, rax
    rcx = v20184;

    // 0x141a6a555: add rcx, rax
    rcx = v20180;

    // 0x141a6a558: add rdx, rcx
    rdx = v20170;

    // 0x141a6a55e: mov rdi, qword ptr [rbp - 0x48]
    rdi = v18804;

    // 0x141a6a566: add rcx, rdx
    rcx = v20208;

    // 0x141a6a573: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v2805;

    // 0x141a6a57d: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v2889;

    // 0x141a6a594: mov r9, r13
    r9 = v19569;

    // 0x141a6a597: imul r9, rdx
    r9 = v20261;

    // 0x141a6a59b: mov rsi, qword ptr [rbp - 0x300]
    rsi = v13074;

    // 0x141a6a5b6: sub rdx, rsi
    rdx = v20305;

    // 0x141a6a5d0: add r9, rsi
    r9 = v20301;

    // 0x141a6a5d3: mov rax, rdi
    rax = v20224;

    // 0x141a6a5d6: mov rsi, qword ptr [rbp - 0x30]
    rsi = v18984;

    // 0x141a6a5da: or rax, rsi
    rax = v20360;

    // 0x141a6a5e5: add r9, rdx
    r9 = v20380;

    // 0x141a6a5e8: mov r10, qword ptr [rbp - 0x128]
    r10 = v6336;

    // 0x141a6a5ef: mov r12, qword ptr [rbp - 0x1b0]
    r12 = v4821;

    // 0x141a6a5f6: add r10, r12
    r10 = v20394;

    // 0x141a6a5f9: mov rsi, qword ptr [rbp - 0x348]
    rsi = v6316;

    // 0x141a6a600: add rsi, rsi
    rsi = v20404;

    // 0x141a6a603: mov rdx, r10
    rdx = v20396;

    // 0x141a6a606: sub rdx, rsi
    rdx = v20414;

    // 0x141a6a617: add rax, rax
    rax = v20441;

    // 0x141a6a61f: lea rdi, [rdx + rbx]
    rdi = v20456;

    // 0x141a6a62a: mov rsi, rdi
    rsi = v20460;

    // 0x141a6a62d: sub rdi, rax
    rdi = v20460;

    // 0x141a6a663: mov r12, qword ptr [rbp - 0x200]
    r12 = v2673;

    // 0x141a6a66a: mov rdx, qword ptr [rbp - 0x10]
    rdx = v18928;

    // 0x141a6a672: mov rdx, qword ptr [rbp - 0x208]
    rdx = v19020;

    // 0x141a6a69e: or rax, rdi
    rax = v20519;

    // 0x141a6a6b3: mov rax, qword ptr [rbp - 0x378]
    rax = v4508;

    // 0x141a6a6ba: sub rcx, rax
    rcx = v20665;

    // 0x141a6a6c6: sub rdx, rcx
    rdx = v20683;

    // 0x141a6a6ce: add rdx, rcx
    rdx = v20679;

    // 0x141a6a6db: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v2805;

    // 0x141a6a6e5: add rax, rdx
    rax = v20699;

    // 0x141a6a6f6: mov r8, qword ptr [rbp - 0x298]
    r8 = v4521;

    // 0x141a6a6fd: mov rdi, r8
    rdi = v20753;

    // 0x141a6a700: shr rdi, cl
    rdi = t248;

    // 0x141a6a703: add rdx, rax
    rdx = v20718;

    // 0x141a6a718: imul r12, rdi
    r12 = t249;

    // 0x141a6a726: imul rcx, rdi
    rcx = t250;

    // 0x141a6a72a: add rcx, r8
    rcx = t251;

    // 0x141a6a72d: mov rdx, qword ptr [rbp - 0x210]
    rdx = v4547;

    // 0x141a6a734: sub rdx, r11
    rdx = t252;

    // 0x141a6a741: add rdx, rax
    rdx = t253;

    // 0x141a6a755: imul r13, rdx
    r13 = v20815;

    // 0x141a6a759: sub rsi, r13
    rsi = t254;

    // 0x141a6a766: add rdx, rsi
    rdx = t255;

    // 0x141a6a769: mov rax, qword ptr [rbp - 0x88]
    rax = v19549;

    // 0x141a6a770: or rax, qword ptr [rbp - 0x30]
    rax = v20872;

    // 0x141a6a774: mov rdi, qword ptr [rbp - 0x198]
    rdi = v18192;

    // 0x141a6a790: mov r8, qword ptr [rbp - 0x2a8]
    r8 = v3301;

    // 0x141a6a7a5: add rsi, r15
    rsi = v20903;

    // 0x141a6a7a8: mov r14, qword ptr [rbp - 0x130]
    r14 = v18070;

    // 0x141a6a7b3: sub r15, rsi
    r15 = v20899;

    // 0x141a6a7c0: add r9, r15
    r9 = v20927;

    // 0x141a6a7c3: mov r10, qword ptr [rbp - 0x1b8]
    r10 = v18132;

    // 0x141a6a7ce: sub r15, r9
    r15 = v20919;

    // 0x141a6a7db: add rbx, r15
    rbx = v20951;

    // 0x141a6a7e2: or rdi, r10
    rdi = v20937;

    // 0x141a6a7e5: or rdi, rax
    rdi = v20874;

    // 0x141a6a7e8: mov r11, qword ptr [rbp - 0x48]
    r11 = v18804;

    // 0x141a6a7ec: or rdi, r11
    rdi = v20972;

    // 0x141a6a7ef: imul rdi, rcx
    rdi = v20795;

    // 0x141a6a7f3: add rdi, r12
    rdi = t256;

    // 0x141a6a7f6: mov r12, qword ptr [rbp - 0x200]
    r12 = v2673;

    // 0x141a6a805: mov rax, qword ptr [rbp - 0x210]
    rax = v20815;

    // 0x141a6a80f: sub rax, rdx
    rax = v21015;

    // 0x141a6a817: add r13, qword ptr [rbp - 0xb8]
    r13 = t257;

    // 0x141a6a81e: add r13, rdx
    r13 = v21035;

    // 0x141a6a821: add r13, rax
    r13 = v21043;

    // 0x141a6a848: sub rcx, rax
    rcx = v21084;

    // 0x141a6a84f: add rcx, rax
    rcx = v21080;

    // 0x141a6a852: mov rdx, qword ptr [rbp - 0x138]
    rdx = v18032;

    // 0x141a6a859: sub rdx, rcx
    rdx = v21106;

    // 0x141a6a877: sub rdi, rcx
    rdi = v21130;

    // 0x141a6a87a: sub rdi, rax
    rdi = v21132;

    // 0x141a6a882: mov rdx, qword ptr [rbp - 0x40]
    rdx = v18331;

    // 0x141a6a886: sub rdx, rcx
    rdx = v21152;

    // 0x141a6a889: sub rdx, rax
    rdx = v21154;

    // 0x141a6a88c: sub rdx, rdi
    rdx = v21162;

    // 0x141a6a88f: mov r8, rdx
    r8 = v21170;

    // 0x141a6a8a4: add rcx, qword ptr [rbp - 0x2a0]
    rcx = v4456;

    // 0x141a6a8ab: add rcx, rax
    rcx = v21194;

    // 0x141a6a8ae: add rcx, rdi
    rcx = v21202;

    // 0x141a6a8be: add rax, rdx
    rax = v21220;

    // 0x141a6a8c9: sub r15, rbx
    r15 = v20943;

    // 0x141a6a8d6: add rax, r15
    rax = v21255;

    // 0x141a6a8de: sub r15, rax
    r15 = v21247;

    // 0x141a6a8e1: mov rcx, rax
    rcx = v21265;

    // 0x141a6a8ee: add rax, r15
    rax = v21279;

    // 0x141a6a8f5: add rsi, qword ptr [rbp - 0x380]
    rsi = v3558;

    // 0x141a6a8fc: add rsi, r9
    rsi = v21293;

    // 0x141a6a8ff: add rsi, rbx
    rsi = v21301;

    // 0x141a6a902: add rsi, rcx
    rsi = v21309;

    // 0x141a6a905: add rsi, rax
    rsi = v21317;

    // 0x141a6a920: pop rbp
    rbp = v2057;

    // 0x141851bc2: mov rbp, rsp
    rbp = v21364;

    // 0x141851bc5: sub rsp, 0xb8
    rsp = 0x7fff001fed78;

    // 0x141851bcc: mov rax, qword ptr [r12]
    rax = v20569;

    // 0x141851bd7: mov rax, qword ptr [r12 + 8]
    rax = v20582;

    // 0x141851be0: mov rax, qword ptr [r12 + 0x30]
    rax = v19865;

    // 0x141851be9: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x141851bf1: mov r8, qword ptr [r12 + 0x198]
    r8 = v21228;

    // 0x141851bf9: lea eax, [rdx + 0x40]
    rax = t258;

    // 0x141851c02: and eax, r9d
    rax = t259;

    // 0x141851c05: mov rcx, rdx
    rcx = v21425;

    // 0x141851c08: mov rdi, rdx
    rdi = v21425;

    // 0x141851c0b: shr rcx, 0x1d
    rcx = t260;

    // 0x141851c14: setb dl
    rdx = t261;

    // 0x141851c17: add ecx, edx
    rcx = t262;

    // 0x141851c19: mov rsi, rcx
    rsi = v21471;

    // 0x141851c1c: shl rsi, 0x1d
    rsi = t263;

    // 0x141851c20: or rax, rsi
    rax = t264;

    // 0x141851c23: mov rsi, rdi
    rsi = v21444;

    // 0x141851c2a: shr rsi, 0x3a
    rsi = t265;

    // 0x141851c34: sete cl
    rcx = t266;

    // 0x141851c37: and dl, cl
    rdx = t267;

    // 0x141851c39: add dl, sil
    rdx = t268;

    // 0x141851c3c: movzx ecx, dl
    rcx = t269;

    // 0x141851c3f: shl rcx, 0x3a
    rcx = t270;

    // 0x141851c4d: and rax, rdx
    rax = t271;

    // 0x141851c50: or rax, rcx
    rax = t272;

    // 0x141851c81: mov rcx, r10
    rcx = v21610;

    // 0x141851c84: sub rcx, rax
    rcx = t273;

    // 0x141851c8b: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x141851c97: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x141851c9f: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x141851cab: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v20230;

    // 0x141851cb7: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v20384;

    // 0x141851cc3: mov rsi, qword ptr [r12 + 0x170]
    rsi = v21051;

    // 0x141851ce4: mov r13, r10
    r13 = v21610;

    // 0x141851cee: mov rcx, r13
    rcx = v21717;

    // 0x141851d01: sub r10, rdi
    r10 = t274;

    // 0x141851d26: mov rdi, rdx
    rdi = v21811;

    // 0x141851d3d: sub rcx, rax
    rcx = v21835;

    // 0x141851d50: add r15, rax
    r15 = v21861;

    // 0x141851d57: add r15, rdx
    r15 = v21869;

    // 0x141851d7d: mov rbx, rsi
    rbx = v21693;

    // 0x141851d8a: mov r11, rsi
    r11 = v21693;

    // 0x141851de7: mov rdi, rsi
    rdi = v21693;

    // 0x141851e82: mov r12, qword ptr [rbp - 0x10]
    r12 = v21427;

    // 0x141851ec5: mov r8, qword ptr [rbp - 0x20]
    r8 = v21811;

    // 0x141851ed2: imul rcx, rsi
    rcx = v22431;

    // 0x141851edd: add rdx, r10
    rdx = v22357;

    // 0x141851ee5: mov rdi, qword ptr [rbp - 0x30]
    rdi = v21412;

    // 0x141851ee9: mov ebx, edi
    rbx = t275;

    // 0x141851eeb: and ebx, ecx
    rbx = t276;

    // 0x141851eed: lea r9d, [rdi + 0x1c]
    r9 = t277;

    // 0x141851ef1: and r9d, ecx
    r9 = t278;

    // 0x141851ef4: mov r8, rdi
    r8 = v22486;

    // 0x141851ef7: mov r13, rdi
    r13 = v22486;

    // 0x141851efa: shr r8, 0x18
    r8 = t279;

    // 0x141851efe: mov r10d, r8d
    r10 = t280;

    // 0x141851f01: and r10d, ecx
    r10 = t281;

    // 0x141851f07: mov rdi, qword ptr [rbp - 0x60]
    rdi = v21444;

    // 0x141851f0b: mov r11, qword ptr [rbp - 0x18]
    r11 = v21775;

    // 0x141851f13: adc r8d, 0
    r8 = t282;

    // 0x141851f25: and ecx, r8d
    rcx = t283;

    // 0x141851f28: shl r8, 0x18
    r8 = t284;

    // 0x141851f2c: or r9, r8
    r9 = t285;

    // 0x141851f2f: mov rdi, r13
    rdi = v22512;

    // 0x141851f32: shr rdi, 0x30
    rdi = t286;

    // 0x141851f47: adc di, 0
    rdi = t287;

    // 0x141851f55: and rdx, r9
    rdx = t288;

    // 0x141851f58: movzx eax, di
    rax = t289;

    // 0x141851f5b: shl rax, 0x30
    rax = t290;

    // 0x141851f5f: or rdx, rax
    rdx = t291;

    // 0x141851f69: sub rax, rdx
    rax = t292;

    // 0x141851f6c: imul rax, rsi
    rax = v22648;

    // 0x141851fc0: mov rdi, r14
    rdi = v22544;

    // 0x141851fc3: xor rdi, rax
    rdi = v22802;

    // 0x141851fca: mov rcx, rdi
    rcx = v22813;

    // 0x141851fd1: mov r10, rdi
    r10 = v22813;

    // 0x141851fe5: mov r11, r14
    r11 = v22544;

    // 0x141851fe8: xor r11, r9
    r11 = v22842;

    // 0x141851fef: mov rcx, r11
    rcx = v22853;

    // 0x141851ff6: mov rsi, r11
    rsi = v22853;

    // 0x141852018: mov r9, r14
    r9 = v22544;

    // 0x14185201b: xor r9, rdi
    r9 = v22904;

    // 0x141852022: mov rcx, r9
    rcx = v22915;

    // 0x141852029: mov rax, r9
    rax = v22915;

    // 0x141852047: mov r9, r14
    r9 = v22544;

    // 0x141852051: xor r9, rdi
    r9 = v22962;

    // 0x141852058: mov rcx, r9
    rcx = v22984;

    // 0x14185205f: mov r11, r9
    r11 = v22984;

    // 0x1418520b3: mov r11, r14
    r11 = v22544;

    // 0x1418520b6: xor r11, r9
    r11 = v23093;

    // 0x1418520bd: mov rcx, r11
    rcx = v23104;

    // 0x1418520c4: mov rbx, r11
    rbx = v23104;

    // 0x1418520ef: mov r10, rcx
    r10 = v23165;

    // 0x141852100: mov r15, qword ptr [rbp - 0x58]
    r15 = v21654;

    // 0x141852104: mov r9, r15
    r9 = v23187;

    // 0x141852107: xor r9, rax
    r9 = t293;

    // 0x14185210a: imul r9, rax
    r9 = t294;

    // 0x14185210e: mov rcx, r9
    rcx = v23198;

    // 0x141852111: shr rcx, 0x3c
    rcx = t295;

    // 0x141852115: mov rsi, r9
    rsi = v23198;

    // 0x141852118: shr rsi, 0x20
    rsi = t296;

    // 0x14185211c: shr rsi, cl
    rsi = t297;

    // 0x141852129: mov rbx, r15
    rbx = v23187;

    // 0x14185212c: mov r13, r15
    r13 = v23187;

    // 0x14185212f: xor rbx, r11
    rbx = t298;

    // 0x141852132: imul rbx, r11
    rbx = t299;

    // 0x141852136: mov rcx, rbx
    rcx = v23240;

    // 0x141852139: shr rcx, 0x3c
    rcx = t300;

    // 0x14185213d: mov r15, rbx
    r15 = v23240;

    // 0x141852140: shr r15, 0x20
    r15 = t301;

    // 0x141852144: shr r15, cl
    r15 = t302;

    // 0x141852147: xor rsi, r9
    rsi = t303;

    // 0x14185214a: imul rsi, rax
    rsi = t304;

    // 0x14185214e: xor r15, rbx
    r15 = t305;

    // 0x141852151: imul r15, r11
    r15 = t306;

    // 0x141852155: xor r15, rsi
    r15 = t307;

    // 0x141852162: xor rax, r15
    rax = t308;

    // 0x14185216f: mov r11, r13
    r11 = v23231;

    // 0x141852172: xor r11, r9
    r11 = t309;

    // 0x141852175: imul r11, r9
    r11 = t310;

    // 0x141852179: mov rcx, r11
    rcx = v23318;

    // 0x14185217c: shr rcx, 0x3c
    rcx = t311;

    // 0x141852180: mov rbx, r11
    rbx = v23318;

    // 0x141852183: shr rbx, 0x20
    rbx = t312;

    // 0x141852187: shr rbx, cl
    rbx = t313;

    // 0x14185218a: xor rbx, r11
    rbx = t314;

    // 0x14185218d: imul rbx, r9
    rbx = t315;

    // 0x141852191: xor rbx, rsi
    rbx = t316;

    // 0x14185219e: xor rcx, rbx
    rcx = t317;

    // 0x1418521a8: mov r14, r12
    r14 = v22366;

    // 0x1418521ab: mov r12, qword ptr [rbp - 8]
    r12 = v21597;

    // 0x1418521c0: sub r9, rdi
    r9 = v23402;

    // 0x1418521c7: or rcx, rax
    rcx = t318;

    // 0x1418521ca: sete al
    rax = t319;

    // 0x1418521d7: mov rbx, r13
    rbx = v23231;

    // 0x1418521da: xor rbx, r11
    rbx = t320;

    // 0x1418521dd: imul rbx, r11
    rbx = t321;

    // 0x1418521e1: mov rcx, rbx
    rcx = v23436;

    // 0x1418521e4: shr rcx, 0x3c
    rcx = t322;

    // 0x1418521e8: mov r15, rbx
    r15 = v23436;

    // 0x1418521eb: shr r15, 0x20
    r15 = t323;

    // 0x1418521ef: shr r15, cl
    r15 = t324;

    // 0x1418521f2: mov rcx, qword ptr [rbp - 0x38]
    rcx = v22656;

    // 0x1418521fa: xor r15, rbx
    r15 = t325;

    // 0x1418521fd: imul r15, r11
    r15 = t326;

    // 0x141852201: mov rdx, r12
    rdx = v23382;

    // 0x141852206: xor r15, rsi
    r15 = t327;

    // 0x14185221b: sete cl
    rcx = t328;

    // 0x141852223: mov rbx, rcx
    rbx = v23517;

    // 0x141852234: mov rdx, r13
    rdx = v23231;

    // 0x141852237: xor rdx, rax
    rdx = t329;

    // 0x14185223a: imul rdx, rax
    rdx = t330;

    // 0x14185223e: mov rcx, rdx
    rcx = v23548;

    // 0x141852241: shr rcx, 0x3c
    rcx = t331;

    // 0x141852245: mov r8, rdx
    r8 = v23548;

    // 0x141852248: shr r8, 0x20
    r8 = t332;

    // 0x14185224c: shr r8, cl
    r8 = t333;

    // 0x14185224f: xor r8, rdx
    r8 = t334;

    // 0x141852252: imul r8, rax
    r8 = t335;

    // 0x141852256: xor r8, rsi
    r8 = t336;

    // 0x141852259: add r9, rdi
    r9 = v23374;

    // 0x14185225c: mov rax, r8
    rax = v23588;

    // 0x14185225f: mov r10, r8
    r10 = v23588;

    // 0x141852262: sub rax, r9
    rax = v23603;

    // 0x14185226f: imul r15, qword ptr [rbp - 0x78]
    r15 = t337;

    // 0x14185227e: mov r12, r15
    r12 = v23617;

    // 0x141852281: xor r12, r11
    r12 = t338;

    // 0x141852284: imul r12, r11
    r12 = t339;

    // 0x141852288: mov rcx, r12
    rcx = v23632;

    // 0x14185228b: shr rcx, 0x3c
    rcx = t340;

    // 0x14185228f: mov rdx, r12
    rdx = v23632;

    // 0x141852292: shr rdx, 0x20
    rdx = t341;

    // 0x141852296: shr rdx, cl
    rdx = t342;

    // 0x1418522a3: add rsi, rax
    rsi = t343;

    // 0x1418522b4: sub rdi, r9
    rdi = v23675;

    // 0x1418522b7: sub rdi, rsi
    rdi = v23677;

    // 0x1418522ba: xor rdx, r12
    rdx = t344;

    // 0x1418522bd: imul rdx, r11
    rdx = t345;

    // 0x1418522cb: mov r12, r15
    r12 = v23617;

    // 0x1418522ce: xor r12, r11
    r12 = t346;

    // 0x1418522d1: imul r12, r11
    r12 = t347;

    // 0x1418522d5: mov rcx, r12
    rcx = v23715;

    // 0x1418522d8: shr rcx, 0x3c
    rcx = t348;

    // 0x1418522dc: mov rax, r12
    rax = v23715;

    // 0x1418522df: shr rax, 0x20
    rax = t349;

    // 0x1418522e3: shr rax, cl
    rax = t350;

    // 0x1418522e6: xor rax, r12
    rax = t351;

    // 0x1418522e9: imul rax, r11
    rax = t352;

    // 0x1418522ed: xor rdx, rax
    rdx = t353;

    // 0x1418522fa: xor r11, rdx
    r11 = t354;

    // 0x141852307: mov r12, r15
    r12 = v23617;

    // 0x14185230a: xor r12, rdx
    r12 = t355;

    // 0x14185230d: imul r12, rdx
    r12 = t356;

    // 0x141852311: mov rcx, r12
    rcx = v23782;

    // 0x141852314: shr rcx, 0x3c
    rcx = t357;

    // 0x141852318: mov r13, r12
    r13 = v23782;

    // 0x14185231b: shr r13, 0x20
    r13 = t358;

    // 0x14185231f: shr r13, cl
    r13 = t359;

    // 0x141852322: xor r13, r12
    r13 = t360;

    // 0x141852325: imul r13, rdx
    r13 = t361;

    // 0x141852329: xor r13, rax
    r13 = t362;

    // 0x141852336: xor rcx, r13
    rcx = t363;

    // 0x14185233c: mov r8, qword ptr [rbp - 0x20]
    r8 = v21811;

    // 0x141852343: movzx r14d, dl
    r14 = 0x0;

    // 0x14185234b: or rcx, r11
    rcx = t364;

    // 0x14185234e: sete r13b
    r13 = t365;

    // 0x141852352: and r13b, r8b
    r13 = t366;

    // 0x141852363: mov r11, r15
    r11 = v23617;

    // 0x141852366: xor r11, rdx
    r11 = t367;

    // 0x141852369: imul r11, rdx
    r11 = t368;

    // 0x14185236d: mov rcx, r11
    rcx = v23893;

    // 0x141852370: shr rcx, 0x3c
    rcx = t369;

    // 0x141852374: mov r12, r11
    r12 = v23893;

    // 0x141852377: shr r12, 0x20
    r12 = t370;

    // 0x14185237b: shr r12, cl
    r12 = t371;

    // 0x14185237e: xor r12, r11
    r12 = t372;

    // 0x141852381: imul r12, rdx
    r12 = t373;

    // 0x141852385: xor r12, rax
    r12 = t374;

    // 0x141852398: sete r11b
    r11 = t375;

    // 0x14185239c: movabs r12, 0x44bbaaab3aab366f
    r12 = 0x44bbaaab3aab366f;

    // 0x1418523a6: xor r15, r12
    r15 = t376;

    // 0x1418523a9: imul r15, r12
    r15 = t377;

    // 0x1418523ad: mov rcx, r15
    rcx = v23968;

    // 0x1418523b0: shr rcx, 0x3c
    rcx = t378;

    // 0x1418523b4: mov rdx, r15
    rdx = v23968;

    // 0x1418523b7: shr rdx, 0x20
    rdx = t379;

    // 0x1418523bb: shr rdx, cl
    rdx = t380;

    // 0x1418523c2: and r11d, ecx
    r11 = 0x0;

    // 0x1418523c5: xor rdx, r15
    rdx = t381;

    // 0x1418523c8: imul rdx, r12
    rdx = t382;

    // 0x1418523cc: xor rdx, rax
    rdx = t383;

    // 0x1418523cf: mov rax, rdx
    rax = v24017;

    // 0x1418523d2: sub rax, r9
    rax = v24024;

    // 0x1418523d5: sub rax, rsi
    rax = v24026;

    // 0x1418523d8: sub rax, rdi
    rax = v24034;

    // 0x1418523e5: add rcx, rax
    rcx = t384;

    // 0x1418523e8: add r9, qword ptr [rbp - 0x88]
    r9 = v21386;

    // 0x1418523ef: add r9, rsi
    r9 = v24060;

    // 0x1418523f2: add r9, rdi
    r9 = v24068;

    // 0x141852406: add r9, rcx
    r9 = v24090;

    // 0x141852409: mov rdi, r9
    rdi = v24098;

    // 0x141852410: mov rcx, qword ptr [rbp - 0x50]
    rcx = v21399;

    // 0x141852414: mov rsi, qword ptr [rbp - 0x90]
    rsi = v22544;

    // 0x14185241b: sub rcx, rsi
    rcx = v24119;

    // 0x14185241e: mov r15, qword ptr [rbp - 8]
    r15 = v23517;

    // 0x141852422: mov rax, r15
    rax = v24131;

    // 0x141852425: mov r9, qword ptr [rbp - 0x18]
    r9 = v23384;

    // 0x141852429: or rax, r9
    rax = v24135;

    // 0x141852430: add rax, rsi
    rax = v24121;

    // 0x141852456: sub rcx, rax
    rcx = v24173;

    // 0x141852459: mov r13, r14
    r13 = v23849;

    // 0x141852460: sub rsi, rax
    rsi = v24177;

    // 0x141852463: sub rsi, rcx
    rsi = v24195;

    // 0x141852466: add rcx, rax
    rcx = v24148;

    // 0x141852469: imul rsi, r11
    rsi = 0x0;

    // 0x14185246d: add rcx, rsi
    rcx = v24219;

    // 0x141852470: mov rbx, qword ptr [rbp - 0x68]
    rbx = v21000;

    // 0x141852485: mov r8, qword ptr [rbp - 0x48]
    r8 = v21626;

    // 0x141852489: and rcx, r8
    rcx = t385;

    // 0x14185248c: add rcx, rcx
    rcx = t386;

    // 0x141852499: add rax, r8
    rax = t387;

    // 0x1404066ce: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x66;
    *(uint64_t*)0x7fff001fee38 = 0x1404066d3;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t388;
    *(uint8_t*)0x7fff001fee4e = t389;
    *(uint8_t*)0x7fff001fee4d = t390;
    *(uint8_t*)0x7fff001fee4c = t391;
    *(uint8_t*)0x7fff001fee4b = t392;
    *(uint8_t*)0x7fff001fee4a = t393;
    *(uint8_t*)0x7fff001fee49 = t394;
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
    *(uint8_t*)0x7fff001fee77 = t395;
    *(uint8_t*)0x7fff001fee76 = t396;
    *(uint8_t*)0x7fff001fee75 = t397;
    *(uint8_t*)0x7fff001fee74 = t398;
    *(uint8_t*)0x7fff001fee73 = t399;
    *(uint8_t*)0x7fff001fee72 = t400;
    *(uint8_t*)0x7fff001fee71 = t401;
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
    *(uint8_t*)0x7fff001fee97 = t402;
    *(uint8_t*)0x7fff001fee96 = t403;
    *(uint8_t*)0x7fff001fee95 = t404;
    *(uint8_t*)0x7fff001fee94 = t405;
    *(uint8_t*)0x7fff001fee93 = t406;
    *(uint8_t*)0x7fff001fee92 = t407;
    *(uint8_t*)0x7fff001fee91 = t408;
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
    *(uint8_t*)0x7fff001feecf = t409;
    *(uint8_t*)0x7fff001feece = t410;
    *(uint8_t*)0x7fff001feecd = t411;
    *(uint8_t*)0x7fff001feecc = t412;
    *(uint8_t*)0x7fff001feecb = t413;
    *(uint8_t*)0x7fff001feeca = t414;
    *(uint8_t*)0x7fff001feec9 = t415;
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
    *(uint8_t*)0x7fff001fee27 = t416;
    *(uint8_t*)0x7fff001fee26 = t417;
    *(uint8_t*)0x7fff001fee25 = t418;
    *(uint8_t*)0x7fff001fee24 = t419;
    *(uint8_t*)0x7fff001fee23 = t420;
    *(uint8_t*)0x7fff001fee22 = t421;
    *(uint8_t*)0x7fff001fee21 = t422;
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
    *(uint8_t*)0x7fff001fef2f = t423;
    *(uint8_t*)0x7fff001fef2e = t424;
    *(uint8_t*)0x7fff001fef2d = t425;
    *(uint8_t*)0x7fff001fef2c = t426;
    *(uint8_t*)0x7fff001fef2b = t427;
    *(uint8_t*)0x7fff001fef2a = t428;
    *(uint8_t*)0x7fff001fef29 = t429;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t430;
    *(uint8_t*)0x7fff001fef3e = t431;
    *(uint8_t*)0x7fff001fef3d = t432;
    *(uint8_t*)0x7fff001fef3c = t433;
    *(uint8_t*)0x7fff001fef3b = t434;
    *(uint8_t*)0x7fff001fef3a = t435;
    *(uint8_t*)0x7fff001fef39 = t436;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t437;
    *(uint8_t*)0x7fff001fef46 = t438;
    *(uint8_t*)0x7fff001fef45 = t439;
    *(uint8_t*)0x7fff001fef44 = t440;
    *(uint8_t*)0x7fff001fef43 = t441;
    *(uint8_t*)0x7fff001fef42 = t442;
    *(uint8_t*)0x7fff001fef41 = t443;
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
    *(uint8_t*)0x7fff001fef67 = t444;
    *(uint8_t*)0x7fff001fef66 = t445;
    *(uint8_t*)0x7fff001fef65 = t446;
    *(uint8_t*)0x7fff001fef64 = t447;
    *(uint8_t*)0x7fff001fef63 = t448;
    *(uint8_t*)0x7fff001fef62 = t449;
    *(uint8_t*)0x7fff001fef61 = t450;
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
    *(uint8_t*)0x7fff001fef97 = t451;
    *(uint8_t*)0x7fff001fef96 = t452;
    *(uint8_t*)0x7fff001fef95 = t453;
    *(uint8_t*)0x7fff001fef94 = t454;
    *(uint8_t*)0x7fff001fef93 = t455;
    *(uint8_t*)0x7fff001fef92 = t456;
    *(uint8_t*)0x7fff001fef91 = t457;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t458;
    *(uint8_t*)0x7fff001fef9e = t459;
    *(uint8_t*)0x7fff001fef9d = t460;
    *(uint8_t*)0x7fff001fef9c = t461;
    *(uint8_t*)0x7fff001fef9b = t462;
    *(uint8_t*)0x7fff001fef9a = t463;
    *(uint8_t*)0x7fff001fef99 = t464;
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
    *(uint8_t*)0x7fff001fefb7 = t465;
    *(uint8_t*)0x7fff001fefb6 = t466;
    *(uint8_t*)0x7fff001fefb5 = t467;
    *(uint8_t*)0x7fff001fefb4 = t468;
    *(uint8_t*)0x7fff001fefb3 = t469;
    *(uint8_t*)0x7fff001fefb2 = t470;
    *(uint8_t*)0x7fff001fefb1 = t471;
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

    // 0x1404066dd: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400e03d1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400e03e2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141a67244: push rbp
    *(uint8_t*)0x7fff001fee37 = t444;
    *(uint8_t*)0x7fff001fee36 = t445;
    *(uint8_t*)0x7fff001fee35 = t446;
    *(uint8_t*)0x7fff001fee34 = t447;
    *(uint8_t*)0x7fff001fee33 = t448;
    *(uint8_t*)0x7fff001fee32 = t449;
    *(uint8_t*)0x7fff001fee31 = t450;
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
    *(bytes<0>*)<sym> = 0x8d6c3217d37cfd20;

    // 0x141a672a9: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v2874;

    // 0x141a672c1: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xf217445d2d8aa784;

    // 0x141a672c7: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v2908;

    // 0x141a672d7: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xf217445d2d8aa783;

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
    *(uint8_t*)0x7fff001feba7 = t472;
    *(uint8_t*)0x7fff001feba6 = t473;
    *(uint8_t*)0x7fff001feba5 = t474;
    *(uint8_t*)0x7fff001feba4 = t475;
    *(uint8_t*)0x7fff001feba3 = t476;
    *(uint8_t*)0x7fff001feba2 = t477;
    *(uint8_t*)0x7fff001feba1 = t478;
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
    *(uint8_t*)0x7fff001feae7 = t479;
    *(uint8_t*)0x7fff001feae6 = t480;
    *(uint8_t*)0x7fff001feae5 = t481;
    *(uint8_t*)0x7fff001feae4 = t482;
    *(uint8_t*)0x7fff001feae3 = t483;
    *(uint8_t*)0x7fff001feae2 = t484;
    *(uint8_t*)0x7fff001feae1 = t485;
    *(uint64_t*)0x7fff001feae0 = v4469;

    // 0x141a6780e: mov qword ptr [rbp - 0x278], rcx
    *(uint8_t*)0x7fff001febbf = t486;
    *(uint8_t*)0x7fff001febbe = t487;
    *(uint8_t*)0x7fff001febbd = t488;
    *(uint8_t*)0x7fff001febbc = t489;
    *(uint8_t*)0x7fff001febbb = t490;
    *(uint8_t*)0x7fff001febba = t491;
    *(uint8_t*)0x7fff001febb9 = t492;
    *(uint64_t*)0x7fff001febb8 = v4482;

    // 0x141a6781c: mov qword ptr [rbp - 0x370], rcx
    *(uint8_t*)0x7fff001feac7 = t493;
    *(uint8_t*)0x7fff001feac6 = t494;
    *(uint8_t*)0x7fff001feac5 = t495;
    *(uint8_t*)0x7fff001feac4 = t496;
    *(uint8_t*)0x7fff001feac3 = t497;
    *(uint8_t*)0x7fff001feac2 = t498;
    *(uint8_t*)0x7fff001feac1 = t499;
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
    *(uint8_t*)0x7fff001feb9f = t500;
    *(uint8_t*)0x7fff001feb9e = t501;
    *(uint8_t*)0x7fff001feb9d = t502;
    *(uint8_t*)0x7fff001feb9c = t503;
    *(uint8_t*)0x7fff001feb9b = t504;
    *(uint8_t*)0x7fff001feb9a = t505;
    *(uint8_t*)0x7fff001feb99 = t506;
    *(uint64_t*)0x7fff001feb98 = v4521;

    // 0x141a67846: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t507;
    *(uint8_t*)0x7fff001fedae = t508;
    *(uint8_t*)0x7fff001fedad = t509;
    *(uint8_t*)0x7fff001fedac = t510;
    *(uint8_t*)0x7fff001fedab = t511;
    *(uint8_t*)0x7fff001fedaa = t512;
    *(uint8_t*)0x7fff001feda9 = t513;
    *(uint64_t*)0x7fff001feda8 = v4534;

    // 0x141a67854: mov qword ptr [rbp - 0x210], rcx
    *(uint8_t*)0x7fff001fec27 = t514;
    *(uint8_t*)0x7fff001fec26 = t515;
    *(uint8_t*)0x7fff001fec25 = t516;
    *(uint8_t*)0x7fff001fec24 = t517;
    *(uint8_t*)0x7fff001fec23 = t518;
    *(uint8_t*)0x7fff001fec22 = t519;
    *(uint8_t*)0x7fff001fec21 = t520;
    *(uint64_t*)0x7fff001fec20 = v4547;

    // 0x141a67862: mov qword ptr [rbp - 0xb8], r15
    *(uint64_t*)0x7fff001fed78 = v2889;

    // 0x141a67875: mov qword ptr [r12 + rdx], r15
    *(uint64_t*)0x7fff001fedc8 = v2889;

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
    *(uint8_t*)0x7fff001fed77 = 0x46;
    *(uint8_t*)0x7fff001fed76 = 0xd4;
    *(uint8_t*)0x7fff001fed75 = 0xe3;
    *(uint8_t*)0x7fff001fed74 = 0x6e;
    *(uint8_t*)0x7fff001fed73 = 0xf1;
    *(uint8_t*)0x7fff001fed72 = 0x12;
    *(uint8_t*)0x7fff001fed71 = 0x7;
    *(uint64_t*)0x7fff001fed70 = v2805;

    // 0x141a67c08: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0xdf;
    *(uint8_t*)0x7fff001fed66 = 0x39;
    *(uint8_t*)0x7fff001fed65 = 0xbb;
    *(uint8_t*)0x7fff001fed64 = 0x64;
    *(uint64_t*)0x7fff001fed60 = v5632;

    // 0x141a67c1c: mov qword ptr [rbp - 0x130], r10
    *(uint64_t*)0x7fff001fed00 = v5462;

    // 0x141a67c39: mov qword ptr [rbp - 0x138], r15
    *(uint64_t*)0x7fff001fecf8 = v5482;

    // 0x141a67c5a: add qword ptr [rbp - 0x128], r12
    *(uint64_t*)0x7fff001fed08 = v4612;

    // 0x141a67c69: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v5755;

    // 0x141a67c6d: add qword ptr [rbp - 0x58], r12
    *(uint64_t*)0x7fff001fedd8 = v4612;

    // 0x141a67c79: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v5789;

    // 0x141a67c7d: add qword ptr [rbp - 0x80], r12
    *(uint64_t*)0x7fff001fedb0 = v4612;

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
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint64_t*)0x7fff001fed18 = v5926;

    // 0x141a67ce4: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v5945;

    // 0x141a67cf9: cmp rcx, rdi
    *(bytes<0>*)<sym> = v5965;

    // 0x141a67d01: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v5976;

    // 0x141a67d76: mov qword ptr [rbp - 0x98], rcx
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
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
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
    *(uint8_t*)0x7fff001fec67 = 0x57;
    *(uint8_t*)0x7fff001fec66 = 0x27;
    *(uint8_t*)0x7fff001fec65 = 0x7b;
    *(uint8_t*)0x7fff001fec64 = 0xbc;
    *(uint64_t*)0x7fff001fec60 = v7675;

    // 0x141a681d0: mov ecx, eax
    *(bytes<0>*)<sym> = t521;

    // 0x141a681dd: lea esi, [r9 + rcx]
    *(bytes<0>*)<sym> = t522;

    // 0x141a681ec: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint64_t*)0x7fff001fed28 = v7748;

    // 0x141a68200: mov eax, ecx
    *(bytes<0>*)<sym> = t522;

    // 0x141a68205: and eax, edx
    *(bytes<0>*)<sym> = t523;

    // 0x141a68207: and ebx, edx
    *(bytes<0>*)<sym> = t524;

    // 0x141a68210: and edx, ecx
    *(bytes<0>*)<sym> = t525;

    // 0x141a68217: add edx, edx
    *(bytes<0>*)<sym> = t526;

    // 0x141a68219: neg edx
    *(bytes<0>*)<sym> = t527;

    // 0x141a6821b: lea r14d, [rsi + rdx]
    *(bytes<0>*)<sym> = t528;

    // 0x141a6821f: add r14d, 0x940
    *(bytes<0>*)<sym> = t529;

    // 0x141a68226: lea r13d, [rsi + rcx]
    *(bytes<0>*)<sym> = t530;

    // 0x141a68232: and r10d, edx
    *(bytes<0>*)<sym> = t524;

    // 0x141a68235: and r13d, edx
    *(bytes<0>*)<sym> = t531;

    // 0x141a68238: and r14d, edx
    *(bytes<0>*)<sym> = t532;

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
    *(uint8_t*)0x7fff001febc7 = t533;
    *(uint8_t*)0x7fff001febc6 = t534;
    *(uint8_t*)0x7fff001febc5 = t535;
    *(uint8_t*)0x7fff001febc4 = t536;
    *(uint8_t*)0x7fff001febc3 = t537;
    *(uint8_t*)0x7fff001febc2 = t538;
    *(uint8_t*)0x7fff001febc1 = t539;
    *(uint64_t*)0x7fff001febc0 = v7784;

    // 0x141a68267: mov r11d, ecx
    *(bytes<0>*)<sym> = t540;

    // 0x141a6826a: shr r11d, 0xd
    *(bytes<0>*)<sym> = t541;

    // 0x141a68272: and r11d, r15d
    *(bytes<0>*)<sym> = t542;

    // 0x141a6827e: mov r9d, ecx
    *(bytes<0>*)<sym> = t540;

    // 0x141a68281: shr r9d, 0xc
    *(bytes<0>*)<sym> = t543;

    // 0x141a6828b: cmp ax, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a68298: and r12d, r15d
    *(bytes<0>*)<sym> = t542;

    // 0x141a682a5: cmp r13d, eax
    *(bytes<0>*)<sym> = t544;

    // 0x141a682ae: cmp r10w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a682ba: and r10d, r15d
    *(bytes<0>*)<sym> = t542;

    // 0x141a682bd: lea ecx, [rdi + rsi]
    *(bytes<0>*)<sym> = t545;

    // 0x141a682c0: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t546;
    *(uint8_t*)0x7fff001fede6 = t547;
    *(uint8_t*)0x7fff001fede5 = t548;
    *(uint8_t*)0x7fff001fede4 = t549;
    *(uint8_t*)0x7fff001fede3 = t550;
    *(uint8_t*)0x7fff001fede2 = t551;
    *(uint8_t*)0x7fff001fede1 = t552;
    *(uint64_t*)0x7fff001fede0 = v8092;

    // 0x141a682c4: add edi, edi
    *(bytes<0>*)<sym> = t553;

    // 0x141a682c6: and edi, 0x97c
    *(bytes<0>*)<sym> = t554;

    // 0x141a682ce: cmp r14w, r13w
    *(bytes<0>*)<sym> = t555;

    // 0x141a682da: add eax, ecx
    *(bytes<0>*)<sym> = t556;

    // 0x141a682de: sub eax, ebx
    *(bytes<0>*)<sym> = t557;

    // 0x141a682e0: sub eax, edi
    *(bytes<0>*)<sym> = t558;

    // 0x141a682e5: shl eax, 0xd
    *(bytes<0>*)<sym> = t559;

    // 0x141a682e8: or eax, r14d
    *(bytes<0>*)<sym> = t560;

    // 0x141a682eb: mov dword ptr [rbp - 0x18], eax
    *(uint8_t*)0x7fff001fee1b = t561;
    *(uint8_t*)0x7fff001fee1a = t562;
    *(uint8_t*)0x7fff001fee19 = t563;
    *(uint32_t*)0x7fff001fee18 = v8180;

    // 0x141a682ee: and ecx, r15d
    *(bytes<0>*)<sym> = t564;

    // 0x141a682f1: mov dword ptr [rbp - 0xc8], ecx
    *(uint8_t*)0x7fff001fed6b = t565;
    *(uint8_t*)0x7fff001fed6a = t566;
    *(uint8_t*)0x7fff001fed69 = t567;
    *(uint32_t*)0x7fff001fed68 = v8195;

    // 0x141a682f7: and r13d, r15d
    *(bytes<0>*)<sym> = t568;

    // 0x141a68306: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v8222;

    // 0x141a68311: mov r14d, r15d
    *(bytes<0>*)<sym> = t569;

    // 0x141a68314: shr r14d, 0x1a
    *(bytes<0>*)<sym> = t570;

    // 0x141a6831b: mov dword ptr [rbp - 0x1c4], ecx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint32_t*)0x7fff001fec6c = 0x0;

    // 0x141a68321: mov eax, r15d
    *(bytes<0>*)<sym> = t569;

    // 0x141a68324: shr eax, 0x19
    *(bytes<0>*)<sym> = t571;

    // 0x141a68329: cmp r11w, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a68338: test r15d, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a68349: cmp r10w, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a68356: test r9d, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a6837d: cmp edx, eax
    *(bytes<0>*)<sym> = t572;

    // 0x141a68382: test dword ptr [rbp - 0x50], 0x1fff
    *(bytes<0>*)<sym> = t573;

    // 0x141a6838c: shr r10d, 0xc
    *(bytes<0>*)<sym> = t574;

    // 0x141a68390: lea r8d, [r14 + r14]
    *(bytes<0>*)<sym> = t575;

    // 0x141a683a1: cmp r13w, dx
    *(bytes<0>*)<sym> = t576;

    // 0x141a683a8: or edi, ebx
    *(bytes<0>*)<sym> = t577;

    // 0x141a683aa: neg edi
    *(bytes<0>*)<sym> = t578;

    // 0x141a683ac: test edi, 0x1fff
    *(bytes<0>*)<sym> = t579;

    // 0x141a683c6: movzx eax, sil
    *(bytes<0>*)<sym> = t580;
    *(bytes<0>*)<sym> = t581;

    // 0x141a683ca: shl eax, 0x1a
    *(bytes<0>*)<sym> = t582;

    // 0x141a683d5: and edx, ecx
    *(bytes<0>*)<sym> = t583;

    // 0x141a683d7: or edx, eax
    *(bytes<0>*)<sym> = t584;

    // 0x141a683d9: mov dword ptr [rbp - 0x18], edx
    *(uint8_t*)0x7fff001fee1b = t585;
    *(uint8_t*)0x7fff001fee1a = t586;
    *(uint8_t*)0x7fff001fee19 = t587;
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
    *(bytes<0>*)<sym> = t588;

    // 0x141a68617: mov dword ptr [rbp - 0x158], r10d
    *(uint8_t*)0x7fff001fecdb = t585;
    *(uint8_t*)0x7fff001fecda = t586;
    *(uint8_t*)0x7fff001fecd9 = t587;
    *(uint32_t*)0x7fff001fecd8 = v8571;

    // 0x141a6866a: mov qword ptr [rbp - 0x160], rcx
    *(uint64_t*)0x7fff001fecd0 = v9450;

    // 0x141a68689: cmp rax, 0x14
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a686e0: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v9597;

    // 0x141a6872d: mov qword ptr [rbp - 0x1f0], rdx
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v9508;

    // 0x141a6873c: mov qword ptr [rbp - 0x1e8], rdx
    *(uint64_t*)0x7fff001fec48 = v9716;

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
    *(uint64_t*)0x7fff001fed68 = v9754;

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
    *(uint64_t*)0x7fff001fed48 = v9958;

    // 0x141a6880e: mov qword ptr [rbp - 0x250], r9
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v10047;

    // 0x141a68823: mov qword ptr [rbp - 0x1a8], r10
    *(uint64_t*)0x7fff001fec88 = v10069;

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
    *(uint64_t*)0x7fff001fedc8 = v10330;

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
    *(uint32_t*)0x7fff001fecb0 = 0xd7085808;

    // 0x141a689d9: test ebx, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a68a57: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v10827;

    // 0x141a68a76: cmp rax, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a68ad0: mov qword ptr [rbp - 0xb0], rdi
    *(uint64_t*)0x7fff001fed80 = v10981;

    // 0x141a68b22: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v11104;

    // 0x141a68b2a: mov dword ptr [rbp - 0x110], esi
    *(uint32_t*)0x7fff001fed20 = 0x0;

    // 0x141a68b36: mov qword ptr [rbp - 0x1d8], r8
    *(uint8_t*)0x7fff001fec5f = 0x9d;
    *(uint8_t*)0x7fff001fec5e = 0xae;
    *(uint8_t*)0x7fff001fec5d = 0xf2;
    *(uint8_t*)0x7fff001fec5c = 0xfd;
    *(uint8_t*)0x7fff001fec5b = 0x5f;
    *(uint8_t*)0x7fff001fec5a = 0xa5;
    *(uint8_t*)0x7fff001fec59 = 0x47;
    *(uint64_t*)0x7fff001fec58 = v11016;

    // 0x141a68b60: cmp cx, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a68b74: cmp r14w, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a68b88: cmp r10w, r14w
    *(bytes<0>*)<sym> = 0x35d;

    // 0x141a68b9d: cmp di, r10w
    *(bytes<0>*)<sym> = 0xfa00;

    // 0x141a68bc1: mov qword ptr [rbp - 0x188], r13
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v10326;

    // 0x141a68bcd: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v11396;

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
    *(bytes<0>*)<sym> = 0x15bc;

    // 0x141a68c93: cmp r15w, r10w
    *(bytes<0>*)<sym> = 0xf5bc;

    // 0x141a68ca1: cmp r10w, dx
    *(bytes<0>*)<sym> = 0xf5e3;

    // 0x141a68d06: mov eax, eax
    *(bytes<0>*)<sym> = t589;

    // 0x141a68d1a: mov qword ptr [rbp - 0x308], rdx
    *(uint8_t*)0x7fff001feb2f = 0x0;
    *(uint8_t*)0x7fff001feb2e = 0x0;
    *(uint8_t*)0x7fff001feb2d = 0x0;
    *(uint8_t*)0x7fff001feb2c = 0x0;
    *(uint8_t*)0x7fff001feb2b = 0x0;
    *(uint8_t*)0x7fff001feb2a = 0x0;
    *(uint8_t*)0x7fff001feb29 = 0x0;
    *(uint64_t*)0x7fff001feb28 = v11815;

    // 0x141a68d21: add eax, esi
    *(bytes<0>*)<sym> = t590;

    // 0x141a68d2c: mov edx, r10d
    *(bytes<0>*)<sym> = t591;

    // 0x141a68d34: and edx, esi
    *(bytes<0>*)<sym> = t592;

    // 0x141a68d36: mov dword ptr [rbp - 0x140], edx
    *(uint8_t*)0x7fff001fecf3 = t593;
    *(uint8_t*)0x7fff001fecf2 = t594;
    *(uint8_t*)0x7fff001fecf1 = t595;
    *(uint8_t*)0x7fff001fecf0 = t596;
    *(uint32_t*)0x7fff001fecf0 = v11867;

    // 0x141a68d3c: and ecx, esi
    *(bytes<0>*)<sym> = t597;

    // 0x141a68d46: and edx, r8d
    *(bytes<0>*)<sym> = t598;

    // 0x141a68d49: add edx, edx
    *(bytes<0>*)<sym> = t599;

    // 0x141a68d4b: neg edx
    *(bytes<0>*)<sym> = t600;

    // 0x141a68d4d: lea esi, [rax + rdx]
    *(bytes<0>*)<sym> = t601;

    // 0x141a68d50: add esi, 0x536
    *(bytes<0>*)<sym> = t602;

    // 0x141a68d56: lea edi, [rax + r8]
    *(bytes<0>*)<sym> = t603;

    // 0x141a68d62: and r9d, edx
    *(bytes<0>*)<sym> = t597;

    // 0x141a68d65: and edi, edx
    *(bytes<0>*)<sym> = t604;

    // 0x141a68d67: and esi, edx
    *(bytes<0>*)<sym> = t605;

    // 0x141a68d69: mov r11d, r10d
    *(bytes<0>*)<sym> = t591;

    // 0x141a68d6c: shr r11d, 0xd
    *(bytes<0>*)<sym> = t606;

    // 0x141a68d73: and eax, edx
    *(bytes<0>*)<sym> = t607;

    // 0x141a68d7b: mov dword ptr [rbp - 0x22c], eax
    *(uint8_t*)0x7fff001fec07 = t608;
    *(uint8_t*)0x7fff001fec06 = t609;
    *(uint8_t*)0x7fff001fec05 = t610;
    *(uint8_t*)0x7fff001fec04 = t611;
    *(uint32_t*)0x7fff001fec04 = v11976;

    // 0x141a68d81: mov eax, r10d
    *(bytes<0>*)<sym> = t591;

    // 0x141a68d87: shr eax, 0xc
    *(bytes<0>*)<sym> = t612;

    // 0x141a68d8a: mov dword ptr [rbp - 0x144], eax
    *(uint8_t*)0x7fff001fecef = t613;
    *(uint8_t*)0x7fff001fecee = t614;
    *(uint8_t*)0x7fff001feced = t615;
    *(uint8_t*)0x7fff001fecec = t616;
    *(uint32_t*)0x7fff001fecec = v11998;

    // 0x141a68d9f: cmp word ptr [rbp - 0xe8], cx
    *(bytes<0>*)<sym> = t617;

    // 0x141a68db0: mov qword ptr [rbp - 0x2c0], r11
    *(uint8_t*)0x7fff001feb77 = t618;
    *(uint8_t*)0x7fff001feb76 = t619;
    *(uint8_t*)0x7fff001feb75 = t620;
    *(uint8_t*)0x7fff001feb74 = t621;
    *(uint8_t*)0x7fff001feb73 = t622;
    *(uint8_t*)0x7fff001feb72 = t623;
    *(uint8_t*)0x7fff001feb71 = t624;
    *(uint64_t*)0x7fff001feb70 = v11967;

    // 0x141a68db7: add eax, edx
    *(bytes<0>*)<sym> = t625;

    // 0x141a68dbc: and r10d, r13d
    *(bytes<0>*)<sym> = t626;

    // 0x141a68dbf: mov dword ptr [rbp - 0x98], r10d
    *(uint8_t*)0x7fff001fed9b = t627;
    *(uint8_t*)0x7fff001fed9a = t628;
    *(uint8_t*)0x7fff001fed99 = t629;
    *(uint32_t*)0x7fff001fed98 = v12080;

    // 0x141a68dcb: cmp edi, r8d
    *(bytes<0>*)<sym> = t630;

    // 0x141a68dd5: cmp r9w, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a68df6: mov dword ptr [r9 + rcx], r14d
    *(uint8_t*)0x7fff001fedcb = t585;
    *(uint8_t*)0x7fff001fedca = t586;
    *(uint8_t*)0x7fff001fedc9 = t587;
    *(uint32_t*)0x7fff001fedc8 = v8571;

    // 0x141a68dff: and ecx, r13d
    *(bytes<0>*)<sym> = t626;

    // 0x141a68e02: mov dword ptr [rbp - 0x120], ecx
    *(uint8_t*)0x7fff001fed13 = t631;
    *(uint8_t*)0x7fff001fed12 = t632;
    *(uint8_t*)0x7fff001fed11 = t633;
    *(uint32_t*)0x7fff001fed10 = v12162;

    // 0x141a68e08: lea r15d, [rax + r10]
    *(bytes<0>*)<sym> = t634;

    // 0x141a68e0c: add eax, eax
    *(bytes<0>*)<sym> = t635;

    // 0x141a68e0e: and eax, 0x60c
    *(bytes<0>*)<sym> = t636;

    // 0x141a68e16: cmp si, di
    *(bytes<0>*)<sym> = t637;

    // 0x141a68e22: add ecx, r15d
    *(bytes<0>*)<sym> = t638;

    // 0x141a68e28: sub ecx, r9d
    *(bytes<0>*)<sym> = t639;

    // 0x141a68e2b: sub ecx, eax
    *(bytes<0>*)<sym> = t640;

    // 0x141a68e2f: shl ecx, 0xd
    *(bytes<0>*)<sym> = t641;

    // 0x141a68e32: or ecx, esi
    *(bytes<0>*)<sym> = t642;

    // 0x141a68e37: mov qword ptr [rbp - 0x180], r12
    *(uint8_t*)0x7fff001fecb7 = t643;
    *(uint8_t*)0x7fff001fecb6 = t644;
    *(uint8_t*)0x7fff001fecb5 = t645;
    *(uint8_t*)0x7fff001fecb4 = t646;
    *(uint8_t*)0x7fff001fecb3 = t647;
    *(uint8_t*)0x7fff001fecb2 = t648;
    *(uint8_t*)0x7fff001fecb1 = t649;
    *(uint64_t*)0x7fff001fecb0 = v11996;

    // 0x141a68e3e: mov edi, esi
    *(bytes<0>*)<sym> = t650;

    // 0x141a68e40: shr edi, 0x1a
    *(bytes<0>*)<sym> = t651;

    // 0x141a68e46: mov qword ptr [rbp - 0x2c8], rdi
    *(uint8_t*)0x7fff001feb6f = t652;
    *(uint8_t*)0x7fff001feb6e = t653;
    *(uint8_t*)0x7fff001feb6d = t654;
    *(uint8_t*)0x7fff001feb6c = t655;
    *(uint8_t*)0x7fff001feb6b = t656;
    *(uint8_t*)0x7fff001feb6a = t657;
    *(uint8_t*)0x7fff001feb69 = t658;
    *(uint64_t*)0x7fff001feb68 = v12280;

    // 0x141a68e4d: mov edi, esi
    *(bytes<0>*)<sym> = t650;

    // 0x141a68e4f: shr edi, 0x19
    *(bytes<0>*)<sym> = t659;

    // 0x141a68e52: mov dword ptr [rbp - 0x230], edi
    *(uint8_t*)0x7fff001fec03 = t660;
    *(uint8_t*)0x7fff001fec02 = t661;
    *(uint8_t*)0x7fff001fec01 = t662;
    *(uint8_t*)0x7fff001fec00 = t663;
    *(uint32_t*)0x7fff001fec00 = v12303;

    // 0x141a68e6e: and r14d, r13d
    *(bytes<0>*)<sym> = t664;

    // 0x141a68e71: and ebx, r13d
    *(bytes<0>*)<sym> = t665;

    // 0x141a68e74: mov dword ptr [rbp - 0x118], ebx
    *(uint8_t*)0x7fff001fed1b = t666;
    *(uint8_t*)0x7fff001fed1a = t667;
    *(uint8_t*)0x7fff001fed19 = t668;
    *(uint32_t*)0x7fff001fed18 = v12353;

    // 0x141a68e81: cmp word ptr [rbp - 0x110], r12w
    *(bytes<0>*)<sym> = t669;

    // 0x141a68e8d: lea r13d, [rdx + r11]
    *(bytes<0>*)<sym> = t670;

    // 0x141a68e91: test r13d, 0x1fff
    *(bytes<0>*)<sym> = t671;

    // 0x141a68ea5: test r15d, 0x1fff
    *(bytes<0>*)<sym> = t672;

    // 0x141a68eb8: cmp r14d, esi
    *(bytes<0>*)<sym> = t673;

    // 0x141a68ec2: cmp word ptr [rbp - 0x120], r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a68ed6: test ebx, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a68ee8: lea edi, [rdx + rdx]
    *(bytes<0>*)<sym> = t674;

    // 0x141a68eef: mov ebx, r9d
    *(bytes<0>*)<sym> = t675;

    // 0x141a68efb: cmp word ptr [rbp - 0x118], r14w
    *(bytes<0>*)<sym> = t676;

    // 0x141a68f32: movzx eax, dl
    *(bytes<0>*)<sym> = t677;
    *(bytes<0>*)<sym> = t678;

    // 0x141a68f35: shl eax, 0x1a
    *(bytes<0>*)<sym> = t679;

    // 0x141a68f3d: and ecx, edx
    *(bytes<0>*)<sym> = t680;

    // 0x141a68f3f: or ecx, eax
    *(bytes<0>*)<sym> = t681;

    // 0x141a68f44: sub ecx, eax
    *(bytes<0>*)<sym> = t682;

    // 0x141a68f7f: cmp rcx, 0x50
    *(bytes<0>*)<sym> = t683;

    // 0x141a68f83: adc eax, 0
    *(bytes<0>*)<sym> = t684;

    // 0x141a68fd4: mov qword ptr [rbp - 0x158], r9
    *(uint8_t*)0x7fff001fecdf = t685;
    *(uint8_t*)0x7fff001fecde = t686;
    *(uint8_t*)0x7fff001fecdd = t687;
    *(uint8_t*)0x7fff001fecdc = t688;
    *(uint8_t*)0x7fff001fecdb = t689;
    *(uint8_t*)0x7fff001fecda = t690;
    *(uint8_t*)0x7fff001fecd9 = t691;
    *(uint64_t*)0x7fff001fecd8 = v12804;

    // 0x141a69055: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = t692;
    *(uint8_t*)0x7fff001fedae = t693;
    *(uint8_t*)0x7fff001fedad = t694;
    *(uint8_t*)0x7fff001fedac = t695;
    *(uint8_t*)0x7fff001fedab = t696;
    *(uint8_t*)0x7fff001fedaa = t697;
    *(uint8_t*)0x7fff001feda9 = t698;
    *(uint64_t*)0x7fff001feda8 = v12931;

    // 0x141a69061: mov qword ptr [rbp - 0x2e0], rsi
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint64_t*)0x7fff001feb50 = v12950;

    // 0x141a69079: cmp rcx, 0x1c
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a690cc: mov qword ptr [rbp - 0x300], rbx
    *(uint8_t*)0x7fff001feb37 = 0xb4;
    *(uint8_t*)0x7fff001feb36 = 0x9a;
    *(uint8_t*)0x7fff001feb35 = 0x60;
    *(uint8_t*)0x7fff001feb34 = 0xdc;
    *(uint8_t*)0x7fff001feb33 = 0xfb;
    *(uint8_t*)0x7fff001feb32 = 0x6;
    *(uint8_t*)0x7fff001feb31 = 0x92;
    *(uint64_t*)0x7fff001feb30 = v13074;

    // 0x141a690de: mov qword ptr [rbp - 0x2e8], r13
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint64_t*)0x7fff001feb48 = v13103;

    // 0x141a69110: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0xfffffffefb0692b7;

    // 0x141a69120: mov qword ptr [rbp - 0x2f8], rbx
    *(uint8_t*)0x7fff001feb3f = 0x9;
    *(uint8_t*)0x7fff001feb3e = 0x51;
    *(uint8_t*)0x7fff001feb3d = 0x18;
    *(uint8_t*)0x7fff001feb3c = 0xf6;
    *(uint8_t*)0x7fff001feb3b = 0x22;
    *(uint8_t*)0x7fff001feb3a = 0xe7;
    *(uint8_t*)0x7fff001feb39 = 0x97;
    *(uint64_t*)0x7fff001feb38 = v13184;

    // 0x141a69175: mov qword ptr [rbp - 0x2d8], rax
    *(uint8_t*)0x7fff001feb5f = 0x9;
    *(uint8_t*)0x7fff001feb5e = 0x51;
    *(uint8_t*)0x7fff001feb5d = 0x18;
    *(uint8_t*)0x7fff001feb5c = 0xf6;
    *(uint8_t*)0x7fff001feb5b = 0x22;
    *(uint8_t*)0x7fff001feb5a = 0xe7;
    *(uint8_t*)0x7fff001feb59 = 0x97;
    *(uint64_t*)0x7fff001feb58 = v13283;

    // 0x141a691b3: mov qword ptr [rbp - 0x120], rcx
    *(uint64_t*)0x7fff001fed10 = v13353;

    // 0x141a69205: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v13465;

    // 0x141a69217: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v13505;

    // 0x141a6922a: mov dword ptr [rbp - 0x10], ebx
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x141a6923c: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v13578;

    // 0x141a6927e: lea ecx, [rax + rsi]
    *(bytes<0>*)<sym> = t699;

    // 0x141a69296: and edx, 0x729
    *(bytes<0>*)<sym> = t700;

    // 0x141a6929c: add edx, edx
    *(bytes<0>*)<sym> = t701;

    // 0x141a692a3: add esi, 0x1729
    *(bytes<0>*)<sym> = t702;

    // 0x141a692ac: sub esi, edx
    *(bytes<0>*)<sym> = t703;

    // 0x141a692b7: mov dword ptr [rbp - 0x50], edx
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x141a692c6: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v13819;

    // 0x141a692de: mov dword ptr [rbp - 0x38], r11d
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x141a692ec: mov qword ptr [rbp - 0xa8], r11
    *(uint64_t*)0x7fff001fed88 = v13868;

    // 0x141a69302: mov qword ptr [rbp - 0xa0], r11
    *(uint64_t*)0x7fff001fed90 = v13897;

    // 0x141a69310: mov dword ptr [rbp - 0x70], r11d
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x141a69317: mov qword ptr [rbp - 0x100], r13
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v13931;

    // 0x141a69327: mov qword ptr [rbp - 0x2b8], r12
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint64_t*)0x7fff001feb78 = v13961;

    // 0x141a6932e: and ecx, eax
    *(bytes<0>*)<sym> = t704;

    // 0x141a69330: mov dword ptr [rbp - 0x168], ecx
    *(uint8_t*)0x7fff001feccb = t705;
    *(uint8_t*)0x7fff001fecca = t706;
    *(uint8_t*)0x7fff001fecc9 = t707;
    *(uint32_t*)0x7fff001fecc8 = v13979;

    // 0x141a69343: mov qword ptr [rbp - 0x170], r15
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v14008;

    // 0x141a6934a: and r9d, eax
    *(bytes<0>*)<sym> = t704;

    // 0x141a6934d: mov qword ptr [rbp - 0x160], r9
    *(uint8_t*)0x7fff001fecd7 = t708;
    *(uint8_t*)0x7fff001fecd6 = t709;
    *(uint8_t*)0x7fff001fecd5 = t710;
    *(uint8_t*)0x7fff001fecd4 = t711;
    *(uint8_t*)0x7fff001fecd3 = t712;
    *(uint8_t*)0x7fff001fecd2 = t713;
    *(uint8_t*)0x7fff001fecd1 = t714;
    *(uint64_t*)0x7fff001fecd0 = v14027;

    // 0x141a69354: and r14d, eax
    *(bytes<0>*)<sym> = t715;

    // 0x141a69357: mov dword ptr [rbp - 0x21c], r14d
    *(uint8_t*)0x7fff001fec17 = t716;
    *(uint8_t*)0x7fff001fec16 = t717;
    *(uint8_t*)0x7fff001fec15 = t718;
    *(uint8_t*)0x7fff001fec14 = t719;
    *(uint32_t*)0x7fff001fec14 = v14045;

    // 0x141a6935e: and esi, eax
    *(bytes<0>*)<sym> = t720;

    // 0x141a69360: mov dword ptr [rbp - 0x220], esi
    *(uint8_t*)0x7fff001fec13 = t721;
    *(uint8_t*)0x7fff001fec12 = t722;
    *(uint8_t*)0x7fff001fec11 = t723;
    *(uint8_t*)0x7fff001fec10 = t724;
    *(uint32_t*)0x7fff001fec10 = v14060;

    // 0x141a6938f: mov qword ptr [rbp - 0x1e8], rsi
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v14077;

    // 0x141a6939a: cmp word ptr [rbp - 0x18], cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a693a1: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v14144;

    // 0x141a693b9: mov qword ptr [rbp - 0x110], rdx
    *(uint64_t*)0x7fff001fed20 = v14185;

    // 0x141a693c6: cmp word ptr [rbp - 4], r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a693ce: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v14221;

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
    *(uint64_t*)0x7fff001feb60 = v14292;

    // 0x141a6941b: cmp r12w, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a6942f: cmp r8w, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a69437: mov dword ptr [rbp - 0x118], esi
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint32_t*)0x7fff001fed18 = 0x0;

    // 0x141a6943f: cmp r8w, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a6944a: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v14398;

    // 0x141a69460: mov qword ptr [rbp - 0x2f0], r15
    *(uint8_t*)0x7fff001feb47 = 0xdf;
    *(uint8_t*)0x7fff001feb46 = 0x39;
    *(uint8_t*)0x7fff001feb45 = 0xbb;
    *(uint8_t*)0x7fff001feb44 = 0x64;
    *(uint8_t*)0x7fff001feb43 = 0xc1;
    *(uint8_t*)0x7fff001feb42 = 0x19;
    *(uint8_t*)0x7fff001feb41 = 0x24;
    *(uint64_t*)0x7fff001feb40 = v14415;

    // 0x141a6947b: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v14353;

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
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint32_t*)0x7fff001fecd8 = 0x0;

    // 0x141a694d4: cmp si, word ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a694db: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v14585;

    // 0x141a69503: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v14313;

    // 0x141a69517: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint64_t*)0x7fff001fed48 = v14493;

    // 0x141a6952c: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v14699;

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
    *(uint64_t*)0x7fff001fedc0 = v14805;

    // 0x141a695de: mov qword ptr [rbp - 0x2b0], r10
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint64_t*)0x7fff001feb80 = v14946;

    // 0x141a695ee: mov dword ptr [rbp - 0x13c], ecx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint32_t*)0x7fff001fecf4 = 0x0;

    // 0x141a695f6: mov dword ptr [rbp - 0x14c], ebx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint32_t*)0x7fff001fece4 = 0x0;

    // 0x141a6960a: cmp word ptr [rbp - 0x140], cx
    *(bytes<0>*)<sym> = t725;

    // 0x141a69614: mov dword ptr [rbp - 0xa8], eax
    *(uint32_t*)0x7fff001fed88 = t726;

    // 0x141a69622: cmp word ptr [rbp - 0x170], cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a6962c: mov dword ptr [rbp - 0x108], eax
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint32_t*)0x7fff001fed28 = 0x0;

    // 0x141a696a0: mov dword ptr [rbp - 0xd4], eax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint32_t*)0x7fff001fed5c = 0x0;

    // 0x141a696a9: mov dword ptr [rbp - 0x148], r8d
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint8_t*)0x7fff001fece8 = 0x0;
    *(uint32_t*)0x7fff001fece8 = 0x0;

    // 0x141a696b4: mov dword ptr [rbp - 0x140], eax
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint8_t*)0x7fff001fecf0 = 0x0;
    *(uint32_t*)0x7fff001fecf0 = 0x0;

    // 0x141a69725: add r11d, dword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = t727;

    // 0x141a69742: and ebx, r12d
    *(bytes<0>*)<sym> = t728;

    // 0x141a69745: mov dword ptr [rbp - 0x100], ebx
    *(uint8_t*)0x7fff001fed33 = t729;
    *(uint8_t*)0x7fff001fed32 = t730;
    *(uint8_t*)0x7fff001fed31 = t731;
    *(uint32_t*)0x7fff001fed30 = v15418;

    // 0x141a69754: cmp r12w, word ptr [rbp - 0x168]
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a6975f: mov dword ptr [rbp - 0x168], ebx
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint32_t*)0x7fff001fecc8 = 0x0;

    // 0x141a697b6: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v15600;

    // 0x141a697d1: mov dword ptr [rbp - 0x1a0], r9d
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint32_t*)0x7fff001fec90 = 0x0;

    // 0x141a697db: mov dword ptr [rbp - 0x98], r8d
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x141a697e6: mov dword ptr [rbp - 0x90], eax
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x141a697ee: mov dword ptr [rbp - 0xe0], edi
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x141a697fa: and eax, esi
    *(bytes<0>*)<sym> = t728;

    // 0x141a697fc: mov dword ptr [rbp - 0x150], eax
    *(uint8_t*)0x7fff001fece3 = t732;
    *(uint8_t*)0x7fff001fece2 = t733;
    *(uint8_t*)0x7fff001fece1 = t734;
    *(uint8_t*)0x7fff001fece0 = t735;
    *(uint32_t*)0x7fff001fece0 = v15702;

    // 0x141a69815: cmp di, si
    *(bytes<0>*)<sym> = t736;

    // 0x141a69828: cmp bx, di
    *(bytes<0>*)<sym> = t737;

    // 0x141a6982e: mov dword ptr [rbp - 0x170], eax
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint32_t*)0x7fff001fecc0 = t738;

    // 0x141a69834: shr esi, 0xc
    *(bytes<0>*)<sym> = t739;

    // 0x141a69837: lea edi, [rsi + r11*2]
    *(bytes<0>*)<sym> = t740;

    // 0x141a6983b: and edi, 0x1ad7
    *(bytes<0>*)<sym> = t741;

    // 0x141a69841: mov dword ptr [rbp - 0x160], edi
    *(uint8_t*)0x7fff001fecd3 = t742;
    *(uint8_t*)0x7fff001fecd2 = t743;
    *(uint8_t*)0x7fff001fecd1 = t744;
    *(uint32_t*)0x7fff001fecd0 = v15778;

    // 0x141a69847: add r8d, 0x1d6b
    *(bytes<0>*)<sym> = t745;

    // 0x141a69851: sub r8d, eax
    *(bytes<0>*)<sym> = t746;

    // 0x141a69854: sub r8d, edi
    *(bytes<0>*)<sym> = t747;

    // 0x141a6985a: shl r8d, 0xd
    *(bytes<0>*)<sym> = t748;

    // 0x141a6985e: or r8d, ebx
    *(bytes<0>*)<sym> = t749;

    // 0x141a69861: mov dword ptr [rbp - 0x144], r8d
    *(uint8_t*)0x7fff001fecef = t750;
    *(uint8_t*)0x7fff001fecee = t751;
    *(uint8_t*)0x7fff001feced = t752;
    *(uint8_t*)0x7fff001fecec = t753;
    *(uint32_t*)0x7fff001fecec = v15832;

    // 0x141a6988e: and esi, r15d
    *(bytes<0>*)<sym> = t754;

    // 0x141a69891: mov dword ptr [rbp - 0x178], esi
    *(uint8_t*)0x7fff001fecbb = t755;
    *(uint8_t*)0x7fff001fecba = t756;
    *(uint8_t*)0x7fff001fecb9 = t757;
    *(uint32_t*)0x7fff001fecb8 = v15878;

    // 0x141a69897: and edi, r15d
    *(bytes<0>*)<sym> = t758;

    // 0x141a6989a: mov dword ptr [rbp - 0xe8], edi
    *(uint8_t*)0x7fff001fed4b = t759;
    *(uint8_t*)0x7fff001fed4a = t760;
    *(uint8_t*)0x7fff001fed49 = t761;
    *(uint32_t*)0x7fff001fed48 = v15893;

    // 0x141a698be: mov qword ptr [rbp - 0x1a8], rsi
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v15937;

    // 0x141a698c5: cmp word ptr [rbp - 0x1bc], r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a698dc: test edi, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a698eb: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v15994;

    // 0x141a698f6: cmp word ptr [rbp - 0x23c], r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a6990f: test esi, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a6991f: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v16052;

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
    *(uint64_t*)0x7fff001fedf8 = v16487;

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
    *(uint64_t*)0x7fff001feda8 = v16722;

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
    *(uint64_t*)0x7fff001fedc0 = v16968;

    // 0x141a69bd2: cmp word ptr [rbp - 0x22c], ax
    *(bytes<0>*)<sym> = t762;

    // 0x141a69bdc: mov esi, dword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = t726;

    // 0x141a69beb: test ecx, 0x1fff
    *(bytes<0>*)<sym> = t763;

    // 0x141a69bfa: mov dword ptr [rbp - 0xa8], esi
    *(uint32_t*)0x7fff001fed88 = t764;

    // 0x141a69c06: cmp word ptr [rbp - 0x90], ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a69c2e: mov qword ptr [rdx + rcx], rdi
    *(uint64_t*)0x7fff001fedc8 = v17063;

    // 0x141a69c32: test dword ptr [rbp - 0x98], 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a69c94: mov dword ptr [rbp - 0xa0], r13d
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x141a69d26: cmp r13w, word ptr [rbp - 0x100]
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a69d32: test dword ptr [rbp - 0xe0], 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a69dab: mov esi, dword ptr [rbp - 0x170]
    *(bytes<0>*)<sym> = t738;

    // 0x141a69db7: add eax, esi
    *(bytes<0>*)<sym> = t765;

    // 0x141a69db9: neg eax
    *(bytes<0>*)<sym> = t766;

    // 0x141a69dbb: test eax, 0x1fff
    *(bytes<0>*)<sym> = t767;

    // 0x141a69dcc: cmp word ptr [rbp - 0xe8], di
    *(bytes<0>*)<sym> = t768;

    // 0x141a69de5: shr ecx, 0xc
    *(bytes<0>*)<sym> = t769;

    // 0x141a69de8: lea edx, [r12 + r12]
    *(bytes<0>*)<sym> = t770;

    // 0x141a69df3: cmp di, si
    *(bytes<0>*)<sym> = t771;

    // 0x141a69e08: and edx, eax
    *(bytes<0>*)<sym> = t772;

    // 0x141a69e0e: movzx eax, r12b
    *(bytes<0>*)<sym> = t773;
    *(bytes<0>*)<sym> = t774;

    // 0x141a69e12: shl eax, 0x1a
    *(bytes<0>*)<sym> = t775;

    // 0x141a69e15: or edx, eax
    *(bytes<0>*)<sym> = t776;

    // 0x141a69e22: mov dword ptr [rax + rcx], edx
    *(uint8_t*)0x7fff001fedcb = t777;
    *(uint8_t*)0x7fff001fedca = t778;
    *(uint8_t*)0x7fff001fedc9 = t779;
    *(uint32_t*)0x7fff001fedc8 = v17828;

    // 0x141a69ea6: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v17961;

    // 0x141a69ee7: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0xe7;
    *(uint8_t*)0x7fff001fecfe = 0xd6;
    *(uint8_t*)0x7fff001fecfd = 0x94;
    *(uint8_t*)0x7fff001fecfc = 0x78;
    *(uint8_t*)0x7fff001fecfb = 0xad;
    *(uint8_t*)0x7fff001fecfa = 0x32;
    *(uint8_t*)0x7fff001fecf9 = 0xb4;
    *(uint64_t*)0x7fff001fecf8 = v18032;

    // 0x141a69f0c: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v18070;

    // 0x141a69f44: mov qword ptr [rbp - 0x1b8], r8
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v18132;

    // 0x141a69f7a: mov qword ptr [rbp - 0x198], rbx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v18192;

    // 0x141a69fed: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v18331;

    // 0x141a69ffe: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v18360;

    // 0x141a6a0d1: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v18602;

    // 0x141a6a0e4: mov dword ptr [rbp - 0x28], edi
    *(uint32_t*)0x7fff001fee08 = 0x8cfbd00;

    // 0x141a6a0f5: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v18643;

    // 0x141a6a13e: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xeafc33743a1389e4;

    // 0x141a6a1b4: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v18804;

    // 0x141a6a1bf: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v18928;

    // 0x141a6a1f7: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v18984;

    // 0x141a6a208: mov qword ptr [rbp - 0x208], rax
    *(uint8_t*)0x7fff001fec2f = t780;
    *(uint8_t*)0x7fff001fec2e = t781;
    *(uint8_t*)0x7fff001fec2d = t782;
    *(uint8_t*)0x7fff001fec2c = t783;
    *(uint8_t*)0x7fff001fec2b = t784;
    *(uint8_t*)0x7fff001fec2a = t785;
    *(uint8_t*)0x7fff001fec29 = t786;
    *(uint64_t*)0x7fff001fec28 = v19020;

    // 0x141a6a299: mov ecx, r8d
    *(bytes<0>*)<sym> = t787;

    // 0x141a6a2c3: and edx, ecx
    *(bytes<0>*)<sym> = t788;

    // 0x141a6a2ce: mov eax, ecx
    *(bytes<0>*)<sym> = t789;

    // 0x141a6a2d0: and eax, 0x121bf95
    *(bytes<0>*)<sym> = t790;

    // 0x141a6a381: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v19549;

    // 0x141a6a3c8: cmp rax, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a6a3d4: cmp rbx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a6a3da: cmp r15, r11
    *(bytes<0>*)<sym> = v19452;

    // 0x141a6a3e1: cmp r15, rdi
    *(bytes<0>*)<sym> = v19452;

    // 0x141a6a494: mov eax, dword ptr [rbp - 0x180]
    *(bytes<0>*)<sym> = t791;

    // 0x141a6a4c3: and edi, edx
    *(bytes<0>*)<sym> = t792;

    // 0x141a6a4f2: cmp edx, 0x7030629b
    *(bytes<0>*)<sym> = t793;

    // 0x141a6a501: cmp rcx, rdi
    *(bytes<0>*)<sym> = t794;

    // 0x141a6a512: mov dword ptr [r10 + rdi], ebx
    *(uint32_t*)0x7fff001fedc8 = 0x8cfbd00;

    // 0x141a6a516: cmp rax, r11
    *(bytes<0>*)<sym> = v19952;

    // 0x141a6a519: adc r9d, 0
    *(bytes<0>*)<sym> = t795;

    // 0x141a6a51d: cmp rax, rsi
    *(bytes<0>*)<sym> = t796;

    // 0x141a6a520: sbb r9d, edx
    *(bytes<0>*)<sym> = t797;

    // 0x141a6a5c6: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x38;
    *(uint8_t*)0x7fff001fed7e = 0xd7;
    *(uint8_t*)0x7fff001fed7d = 0x84;
    *(uint8_t*)0x7fff001fed7c = 0x3b;
    *(uint64_t*)0x7fff001fed78 = v20323;

    // 0x141a6a5dd: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v20362;

    // 0x141a6a649: cmp rbx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a6a654: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a6a65a: cmp r10, r12
    *(bytes<0>*)<sym> = v20396;

    // 0x141a6a660: cmp r10, rdx
    *(bytes<0>*)<sym> = v20396;

    // 0x141a6a66e: mov qword ptr [r12], rdx
    *(uint64_t*)0x7fff001fee40 = v20569;

    // 0x141a6a679: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t798;
    *(uint8_t*)0x7fff001fee4e = t799;
    *(uint8_t*)0x7fff001fee4d = t800;
    *(uint8_t*)0x7fff001fee4c = t801;
    *(uint8_t*)0x7fff001fee4b = t802;
    *(uint8_t*)0x7fff001fee4a = t803;
    *(uint8_t*)0x7fff001fee49 = t804;
    *(uint64_t*)0x7fff001fee48 = v20582;

    // 0x141a6a67e: mov qword ptr [r12 + 0x30], r14
    *(uint8_t*)0x7fff001fee77 = t805;
    *(uint8_t*)0x7fff001fee76 = t806;
    *(uint8_t*)0x7fff001fee75 = t807;
    *(uint8_t*)0x7fff001fee74 = t808;
    *(uint8_t*)0x7fff001fee73 = t809;
    *(uint8_t*)0x7fff001fee72 = t810;
    *(uint8_t*)0x7fff001fee71 = t811;
    *(uint64_t*)0x7fff001fee70 = v19865;

    // 0x141a6a683: mov qword ptr [r12 + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = t812;
    *(uint8_t*)0x7fff001fee96 = t813;
    *(uint8_t*)0x7fff001fee95 = t814;
    *(uint8_t*)0x7fff001fee94 = t815;
    *(uint8_t*)0x7fff001fee93 = t816;
    *(uint8_t*)0x7fff001fee92 = t817;
    *(uint8_t*)0x7fff001fee91 = t818;
    *(uint64_t*)0x7fff001fee90 = v19939;

    // 0x141a6a688: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t819;
    *(uint8_t*)0x7fff001fef2e = t820;
    *(uint8_t*)0x7fff001fef2d = t821;
    *(uint8_t*)0x7fff001fef2c = t822;
    *(uint8_t*)0x7fff001fef2b = t823;
    *(uint8_t*)0x7fff001fef2a = t824;
    *(uint8_t*)0x7fff001fef29 = t825;
    *(uint64_t*)0x7fff001fef28 = v20230;

    // 0x141a6a690: mov qword ptr [r12 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v20384;

    // 0x141a6a706: mov qword ptr [r12 + 0x128], rdx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v20764;

    // 0x141a6a744: mov qword ptr [rbp - 0x210], rdx
    *(uint8_t*)0x7fff001fec27 = t826;
    *(uint8_t*)0x7fff001fec26 = t827;
    *(uint8_t*)0x7fff001fec25 = t828;
    *(uint8_t*)0x7fff001fec24 = t829;
    *(uint8_t*)0x7fff001fec23 = t830;
    *(uint8_t*)0x7fff001fec22 = t831;
    *(uint8_t*)0x7fff001fec21 = t832;
    *(uint64_t*)0x7fff001fec20 = v20815;

    // 0x141a6a7fd: mov qword ptr [r12 + 0x150], rdi
    *(uint8_t*)0x7fff001fef97 = t833;
    *(uint8_t*)0x7fff001fef96 = t834;
    *(uint8_t*)0x7fff001fef95 = t835;
    *(uint8_t*)0x7fff001fef94 = t836;
    *(uint8_t*)0x7fff001fef93 = t837;
    *(uint8_t*)0x7fff001fef92 = t838;
    *(uint8_t*)0x7fff001fef91 = t839;
    *(uint64_t*)0x7fff001fef90 = v20992;

    // 0x141a6a824: mov qword ptr [r12 + 0x170], r13
    *(uint8_t*)0x7fff001fefb7 = t840;
    *(uint8_t*)0x7fff001fefb6 = t841;
    *(uint8_t*)0x7fff001fefb5 = t842;
    *(uint8_t*)0x7fff001fefb4 = t843;
    *(uint8_t*)0x7fff001fefb3 = t844;
    *(uint8_t*)0x7fff001fefb2 = t845;
    *(uint8_t*)0x7fff001fefb1 = t846;
    *(uint64_t*)0x7fff001fefb0 = v21051;

    // 0x141a6a8c1: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xad;
    *(uint8_t*)0x7fff001fefde = 0x68;
    *(uint8_t*)0x7fff001fefdd = 0x53;
    *(uint8_t*)0x7fff001fefdc = 0xf1;
    *(uint8_t*)0x7fff001fefdb = 0x4b;
    *(uint8_t*)0x7fff001fefda = 0x43;
    *(uint8_t*)0x7fff001fefd9 = 0xb9;
    *(uint64_t*)0x7fff001fefd8 = v21228;

    // 0x141851bc1: push rbp
    *(uint8_t*)0x7fff001fee37 = t847;
    *(uint8_t*)0x7fff001fee36 = t848;
    *(uint8_t*)0x7fff001fee35 = t849;
    *(uint8_t*)0x7fff001fee34 = t850;
    *(uint8_t*)0x7fff001fee33 = t851;
    *(uint8_t*)0x7fff001fee32 = t852;
    *(uint8_t*)0x7fff001fee31 = t853;
    *(uint64_t*)0x7fff001fee30 = v21359;

    // 0x141851bd0: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x3f;
    *(uint8_t*)0x7fff001fedae = 0x30;
    *(uint8_t*)0x7fff001fedad = 0xe;
    *(uint8_t*)0x7fff001fedac = 0x86;
    *(uint8_t*)0x7fff001fedab = 0xe6;
    *(uint8_t*)0x7fff001fedaa = 0xda;
    *(uint8_t*)0x7fff001feda9 = 0xba;
    *(uint64_t*)0x7fff001feda8 = v21386;

    // 0x141851bdc: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t854;
    *(uint8_t*)0x7fff001fede6 = t855;
    *(uint8_t*)0x7fff001fede5 = t856;
    *(uint8_t*)0x7fff001fede4 = t857;
    *(uint8_t*)0x7fff001fede3 = t858;
    *(uint8_t*)0x7fff001fede2 = t859;
    *(uint8_t*)0x7fff001fede1 = t860;
    *(uint64_t*)0x7fff001fede0 = v21399;

    // 0x141851be5: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t861;
    *(uint8_t*)0x7fff001fee06 = t862;
    *(uint8_t*)0x7fff001fee05 = t863;
    *(uint8_t*)0x7fff001fee04 = t864;
    *(uint8_t*)0x7fff001fee03 = t865;
    *(uint8_t*)0x7fff001fee02 = t866;
    *(uint8_t*)0x7fff001fee01 = t867;
    *(uint64_t*)0x7fff001fee00 = v21412;

    // 0x141851bf9: lea eax, [rdx + 0x40]
    *(bytes<0>*)<sym> = t868;

    // 0x141851c02: and eax, r9d
    *(bytes<0>*)<sym> = t869;

    // 0x141851c11: cmp eax, 0x40
    *(bytes<0>*)<sym> = t870;

    // 0x141851c17: add ecx, edx
    *(bytes<0>*)<sym> = t871;

    // 0x141851c26: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t872;
    *(uint8_t*)0x7fff001fedd6 = t873;
    *(uint8_t*)0x7fff001fedd5 = t874;
    *(uint8_t*)0x7fff001fedd4 = t875;
    *(uint8_t*)0x7fff001fedd3 = t876;
    *(uint8_t*)0x7fff001fedd2 = t877;
    *(uint8_t*)0x7fff001fedd1 = t878;
    *(uint64_t*)0x7fff001fedd0 = v21444;

    // 0x141851c2e: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = t879;

    // 0x141851c3c: movzx ecx, dl
    *(bytes<0>*)<sym> = t880;
    *(bytes<0>*)<sym> = t881;

    // 0x141851c5d: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xe729c0078d6a2f9b;

    // 0x141851c70: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xe729c0078d6a2f9c;

    // 0x141851c76: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xee;
    *(uint64_t*)0x7fff001fedc8 = v21000;

    // 0x141851c93: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t882;
    *(uint8_t*)0x7fff001fedee = t883;
    *(uint8_t*)0x7fff001feded = t884;
    *(uint8_t*)0x7fff001fedec = t885;
    *(uint8_t*)0x7fff001fedeb = t886;
    *(uint8_t*)0x7fff001fedea = t887;
    *(uint8_t*)0x7fff001fede9 = t888;
    *(uint64_t*)0x7fff001fede8 = v21626;

    // 0x141851ca7: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x3d;
    *(uint64_t*)0x7fff001fedb0 = v21641;

    // 0x141851cb3: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t889;
    *(uint8_t*)0x7fff001fedde = t890;
    *(uint8_t*)0x7fff001feddd = t891;
    *(uint8_t*)0x7fff001feddc = t892;
    *(uint8_t*)0x7fff001feddb = t893;
    *(uint8_t*)0x7fff001fedda = t894;
    *(uint8_t*)0x7fff001fedd9 = t895;
    *(uint64_t*)0x7fff001fedd8 = v21654;

    // 0x141851cbf: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v21667;

    // 0x141851ccb: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t896;
    *(uint8_t*)0x7fff001fedbe = t897;
    *(uint8_t*)0x7fff001fedbd = t898;
    *(uint8_t*)0x7fff001fedbc = t899;
    *(uint8_t*)0x7fff001fedbb = t900;
    *(uint8_t*)0x7fff001fedba = t901;
    *(uint8_t*)0x7fff001fedb9 = t902;
    *(uint64_t*)0x7fff001fedb8 = v21680;

    // 0x141851cdd: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0xad;
    *(uint8_t*)0x7fff001fee26 = 0x68;
    *(uint8_t*)0x7fff001fee25 = 0x53;
    *(uint8_t*)0x7fff001fee24 = 0xf1;
    *(uint8_t*)0x7fff001fee23 = 0x4b;
    *(uint8_t*)0x7fff001fee22 = 0x43;
    *(uint8_t*)0x7fff001fee21 = 0xb9;
    *(uint64_t*)0x7fff001fee20 = v21427;

    // 0x141851cea: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v21639;

    // 0x141851d04: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v21597;

    // 0x141851d0c: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v21775;

    // 0x141851d20: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xbda04d9a6c60d942;

    // 0x141851d29: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v21811;

    // 0x141851da5: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x1aa2e386;

    // 0x141851db2: cmp r10d, 0xa65766
    *(bytes<0>*)<sym> = 0x1aa2e386;

    // 0x141851dc2: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x1a;
    *(uint8_t*)0x7fff001fed82 = 0xa2;
    *(uint8_t*)0x7fff001fed81 = 0xe3;
    *(uint64_t*)0x7fff001fed80 = v22046;

    // 0x141851dcc: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141851e0d: cmp ebx, r12d
    *(bytes<0>*)<sym> = 0x7cbe498;

    // 0x141851e14: cmp eax, 0x18341b68
    *(bytes<0>*)<sym> = 0xe7cbe498;

    // 0x141851e1e: cmp ecx, 0x5f954d4
    *(bytes<0>*)<sym> = 0x7cbe498;

    // 0x141851e2c: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x7;
    *(uint8_t*)0x7fff001fed8a = 0xcb;
    *(uint8_t*)0x7fff001fed89 = 0xe4;
    *(uint64_t*)0x7fff001fed88 = v22229;

    // 0x141851e36: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141851e42: test r11d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141851e55: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v22304;

    // 0x141851e90: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x9d;
    *(uint8_t*)0x7fff001fed9e = 0xb8;
    *(uint8_t*)0x7fff001fed9d = 0xa7;
    *(uint8_t*)0x7fff001fed9c = 0x2d;
    *(uint8_t*)0x7fff001fed9b = 0x9b;
    *(uint8_t*)0x7fff001fed9a = 0x49;
    *(uint8_t*)0x7fff001fed99 = 0x3a;
    *(uint64_t*)0x7fff001fed98 = v22357;

    // 0x141851ee9: mov ebx, edi
    *(bytes<0>*)<sym> = t903;

    // 0x141851eeb: and ebx, ecx
    *(bytes<0>*)<sym> = t904;

    // 0x141851eed: lea r9d, [rdi + 0x1c]
    *(bytes<0>*)<sym> = t905;

    // 0x141851ef1: and r9d, ecx
    *(bytes<0>*)<sym> = t906;

    // 0x141851efe: mov r10d, r8d
    *(bytes<0>*)<sym> = t907;

    // 0x141851f01: and r10d, ecx
    *(bytes<0>*)<sym> = t908;

    // 0x141851f04: cmp r9d, ebx
    *(bytes<0>*)<sym> = t909;

    // 0x141851f13: adc r8d, 0
    *(bytes<0>*)<sym> = t910;

    // 0x141851f21: mov qword ptr [r11 + r15], rdx
    *(uint8_t*)0x7fff001ff00f = 0x9d;
    *(uint8_t*)0x7fff001ff00e = 0xb8;
    *(uint8_t*)0x7fff001ff00d = 0xa7;
    *(uint8_t*)0x7fff001ff00c = 0x2d;
    *(uint8_t*)0x7fff001ff00b = 0x9b;
    *(uint8_t*)0x7fff001ff00a = 0x49;
    *(uint8_t*)0x7fff001ff009 = 0x3a;
    *(uint64_t*)0x7fff001ff008 = v22476;

    // 0x141851f25: and ecx, r8d
    *(bytes<0>*)<sym> = t911;

    // 0x141851f36: cmp ecx, r10d
    *(bytes<0>*)<sym> = t912;

    // 0x141851f58: movzx eax, di
    *(bytes<0>*)<sym> = t913;
    *(bytes<0>*)<sym> = t914;

    // 0x141851f70: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t915;
    *(uint8_t*)0x7fff001fedfe = t916;
    *(uint8_t*)0x7fff001fedfd = t917;
    *(uint8_t*)0x7fff001fedfc = t918;
    *(uint8_t*)0x7fff001fedfb = t919;
    *(uint8_t*)0x7fff001fedfa = t920;
    *(uint8_t*)0x7fff001fedf9 = t921;
    *(uint64_t*)0x7fff001fedf8 = v22656;

    // 0x141851f9f: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x8758;

    // 0x141851fa5: cmp edi, r9d
    *(bytes<0>*)<sym> = 0x43ac;

    // 0x14185204a: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v22544;

    // 0x141852090: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0xa;
    *(uint8_t*)0x7fff001fedf6 = 0x68;
    *(uint8_t*)0x7fff001fedf5 = 0xf8;
    *(uint8_t*)0x7fff001fedf4 = 0xcc;
    *(uint8_t*)0x7fff001fedf3 = 0x67;
    *(uint8_t*)0x7fff001fedf2 = 0xac;
    *(uint8_t*)0x7fff001fedf1 = 0xac;
    *(uint64_t*)0x7fff001fedf0 = v23049;

    // 0x1418520e2: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x47a535e52a801c1e;

    // 0x1418520f2: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v23165;

    // 0x1418521b2: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v23384;

    // 0x1418521f6: mov dword ptr [rcx + rdx], r8d
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x141852213: cmp r15, rax
    *(bytes<0>*)<sym> = t922;

    // 0x141852226: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v23517;

    // 0x14185235f: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = t923;
    *(uint8_t*)0x7fff001fedfe = t924;
    *(uint8_t*)0x7fff001fedfd = t925;
    *(uint8_t*)0x7fff001fedfc = t926;
    *(uint8_t*)0x7fff001fedfb = t927;
    *(uint8_t*)0x7fff001fedfa = t928;
    *(uint8_t*)0x7fff001fedf9 = t929;
    *(uint64_t*)0x7fff001fedf8 = v23617;

    // 0x141852395: cmp r12, rcx
    *(bytes<0>*)<sym> = t930;

    // 0x14185240c: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0xe5;
    *(uint8_t*)0x7fff001fee16 = 0x63;
    *(uint8_t*)0x7fff001fee15 = 0xd0;
    *(uint8_t*)0x7fff001fee14 = 0x8a;
    *(uint8_t*)0x7fff001fee13 = 0x3e;
    *(uint8_t*)0x7fff001fee12 = 0x9;
    *(uint8_t*)0x7fff001fee11 = 0xca;
    *(uint64_t*)0x7fff001fee10 = v24098;

    // 0x141852442: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v24158;

    // 0x141852474: mov qword ptr [rbx], rdi
    *(uint8_t*)0x7fff001fee47 = 0xe5;
    *(uint8_t*)0x7fff001fee46 = 0x63;
    *(uint8_t*)0x7fff001fee45 = 0xd0;
    *(uint8_t*)0x7fff001fee44 = 0x8a;
    *(uint8_t*)0x7fff001fee43 = 0x3e;
    *(uint8_t*)0x7fff001fee42 = 0x9;
    *(uint8_t*)0x7fff001fee41 = 0xca;
    *(uint64_t*)0x7fff001fee40 = v24106;

    // 0x141852477: mov qword ptr [rbx + 8], rcx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v24223;
```
