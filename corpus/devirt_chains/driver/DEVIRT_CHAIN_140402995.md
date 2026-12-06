# Devirtualized pseudocode — chain driver_140402995

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140402995` |
| seed | `0xe51337f722466782` |
| insns_emulated | `4000` |
| expected_insns | `15395` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14184bd52` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3613 |
| raw mem_writes | 2538 |
| stmts after lifting | 6149 |
| constant-only writes before fold | 4362 |
| constant-only writes after fold  | 4362 |
| byte-stores coalesced | 233 |
| stmts killed by DCE | 2797 |
| CSE duplicate RHS avoided | 17 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0xda25dd35aa7312ef
   rcx = 0x3
   rdx = 0xa8aa11870b09291
   r12 = 0x7ff
   r13 = 0x0
   rsp = 0x7fff001fe930
   rip = 0x14184bd56
```

## CSE common sub-expressions

```
    t1 = (v11827 * v3705)
    t2 = (v11833 * v3874)
    t3 = zext<?>(v11839)
    t4 = zext<?>(v11844)
    t5 = zext<?>(v11852)
    t6 = zext<?>(v11855)
    t7 = (v11865 >> 0x1b)
    t8 = (v11885 >> 0x1b)
    t9 = zext<?>(v11894)
   t10 = zext<?>(v11897)
   t11 = concat(0x0, (((~(v11916) & ~(v11920)) == 1) ? 0x1 : 0x0))
   t12 = zext<?>(v11924)
   t13 = zext<?>(v11933)
   t14 = (v11934 << 0x1b)
   t15 = (v11856 | v11944)
   t16 = (v11829 >> 0x36)
   t17 = (v11835 >> 0x36)
   t18 = zext<?>(v11972)
   t19 = zext<?>(v11981)
   t20 = concat(0x0, (((~(v11998) & ~(v12002)) == 1) ? 0x1 : 0x0))
   t21 = concat(0x0, ((v12020 == 1) ? 0x1 : 0x0))
   t22 = zext<?>(v12024)
   t23 = zext<?>(v12032)
   t24 = zext<?>(v12040)
   t25 = (v11951 & v12049)
   t26 = (v12041 << 0x36)
   t27 = (v12051 - v12065)
   t28 = (v12067 + v12058)
   t29 = (v12510 ^ v12506)
   t30 = (v12512 * v12506)
   t31 = (v12523 >> 0x3c)
   t32 = (v12532 >> 0x20)
   t33 = (v12534 >> (zext<64>(extract<7:0>(v12525)) & 0x3f))
   t34 = (v12541 ^ v12519)
   t35 = (v12557 ^ v12555)
   t36 = (v12559 * v12555)
   t37 = (v12570 >> 0x3c)
   t38 = (v12579 >> 0x20)
   t39 = (v12581 >> (zext<64>(extract<7:0>(v12572)) & 0x3f))
   t40 = (v12548 * v12506)
   t41 = (v12588 ^ v12566)
   t42 = (v12599 * v12555)
   t43 = (v12595 ^ v12606)
   t44 = concat(0x0, ((v12643 == 1) ? 0x1 : 0x0))
   t45 = (v12653 ^ v12651)
   t46 = (v12655 * v12651)
   t47 = (v12666 >> 0x3c)
   t48 = (v12675 >> 0x20)
   t49 = (v12677 >> (zext<64>(extract<7:0>(v12668)) & 0x3f))
   t50 = (v12684 ^ v12662)
   t51 = (v12691 * v12651)
   t52 = (v12698 ^ v12606)
   t53 = concat(0x0, ((v12728 == 1) ? 0x1 : 0x0))
   t54 = (v12738 ^ v12736)
   t55 = (v12740 * v12736)
   t56 = (v12751 >> 0x3c)
   t57 = (v12760 >> 0x20)
   t58 = (v12762 >> (zext<64>(extract<7:0>(v12753)) & 0x3f))
   t59 = (v12769 ^ v12747)
   t60 = (v12776 * v12736)
   t61 = zext<?>(v12787)
   t62 = concat(extract<63:8>(v12788), (((v12728 == 1) ? 0x1 : 0x0) & ((v12643 == 1) ? 0x1 : 0x0)))
   t63 = (v12783 ^ v12606)
   t64 = concat(0x0, ((v12819 == 1) ? 0x1 : 0x0))
   t65 = zext<?>(v12978)
   t66 = zext<?>(v12981)
   t67 = zext<?>(v13002)
   t68 = (v13010 * v13003)
   t69 = (v12864 * v13003)
   t70 = (v13020 * v3887)
   t71 = (v13022 - v13026)
   t72 = (v12883 + v13028)
   t73 = (v13036 * v13003)
   t74 = (v12902 + v13028)
   t75 = (v13048 * v13003)
   t76 = (v12921 + v13028)
   t77 = (v13060 * v13003)
   t78 = (v12942 + v13028)
   t79 = (v13072 * v13003)
   t80 = (v12969 * v13003)
   t81 = (v13003 * v13028)
   t82 = (v13012 + v13092)
   t83 = (v13016 + v13092)
   t84 = (v13088 + v13092)
   t85 = (v13044 + v13092)
   t86 = (v13056 + v13092)
   t87 = (v13068 + v13092)
   t88 = (v13080 + v13092)
   t89 = (v13084 - v13177)
   t90 = -(v13435)
   t91 = (v13445 >> 0x3e)
   t92 = (v13454 >> 0x1f)
   t93 = zext<?>(v13465)
   t94 = zext<?>(v13468)
   t95 = zext<?>(v13485)
   t96 = zext<?>(v13494)
   t97 = zext<?>(v13502)
   t98 = concat(0x0, (((~(v13521) & ~(v13525)) == 1) ? 0x1 : 0x0))
   t99 = zext<?>(v13529)
  t100 = zext<?>(v13538)
  t101 = zext<?>(v13549)
  t102 = concat(extract<63:8>(v13469), (((~(v13559) & ~(v13563)) == 1) ? 0x1 : 0x0))
  t103 = concat(extract<63:8>(v13550), ((v13572 == 1) ? 0x1 : 0x0))
  t104 = concat(0x0, ((((~(v13521) & ~(v13525)) == 1) ? 0x1 : 0x0) & ((v13572 == 1) ? 0x1 : 0x0)))
  t105 = concat(0x0, (((((~(v13521) & ~(v13525)) == 1) ? 0x1 : 0x0) & ((v13572 == 1) ? 0x1 : 0x0)) | (((~(v13559) & ~(v13563)) == 1) ? 0x1 : 0x0)))
  t106 = concat(0x0, ((((((~(v13521) & ~(v13525)) == 1) ? 0x1 : 0x0) & ((v13572 == 1) ? 0x1 : 0x0)) | (((~(v13559) & ~(v13563)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v13447)))
  t107 = concat(0x0, ((v13610 == 0) ? 0x1 : 0x0))
  t108 = zext<?>(v13614)
  t109 = concat(extract<63:8>(v13615), ((v13622 == 0) ? 0x1 : 0x0))
  t110 = concat(extract<63:8>(v13530), ((v13622 == 1) ? 0x1 : 0x0))
  t111 = (v13539 << 0x1f)
  t112 = (v13503 | v13647)
  t113 = concat(0x0, (((v13610 == 0) ? 0x1 : 0x0) & ((v13622 == 1) ? 0x1 : 0x0)))
  t114 = concat(0x0, ((((v13610 == 0) ? 0x1 : 0x0) & ((v13622 == 1) ? 0x1 : 0x0)) | ((v13622 == 0) ? 0x1 : 0x0)))
  t115 = concat(0x0, (((((v13610 == 0) ? 0x1 : 0x0) & ((v13622 == 1) ? 0x1 : 0x0)) | ((v13622 == 0) ? 0x1 : 0x0)) + ((((((~(v13521) & ~(v13525)) == 1) ? 0x1 : 0x0) & ((v13572 == 1) ? 0x1 : 0x0)) | (((~(v13559) & ~(v13563)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v13447))))
  t116 = zext<?>(v13684)
  t117 = (v13685 << 0x3e)
  t118 = (v13654 & v13694)
  t119 = (v13696 | v13687)
  t120 = concat(0x0, ((((((v13610 == 0) ? 0x1 : 0x0) & ((v13622 == 1) ? 0x1 : 0x0)) | ((v13622 == 0) ? 0x1 : 0x0)) + ((((((~(v13521) & ~(v13525)) == 1) ? 0x1 : 0x0) & ((v13572 == 1) ? 0x1 : 0x0)) | (((~(v13559) & ~(v13563)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v13447))) - 0x1))
  t121 = concat(0x0, (((((((v13610 == 0) ? 0x1 : 0x0) & ((v13622 == 1) ? 0x1 : 0x0)) | ((v13622 == 0) ? 0x1 : 0x0)) + ((((((~(v13521) & ~(v13525)) == 1) ? 0x1 : 0x0) & ((v13572 == 1) ? 0x1 : 0x0)) | (((~(v13559) & ~(v13563)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v13447))) - 0x1) & 0x2))
  t122 = concat(0x0, ((((((((v13610 == 0) ? 0x1 : 0x0) & ((v13622 == 1) ? 0x1 : 0x0)) | ((v13622 == 0) ? 0x1 : 0x0)) + ((((((~(v13521) & ~(v13525)) == 1) ? 0x1 : 0x0) & ((v13572 == 1) ? 0x1 : 0x0)) | (((~(v13559) & ~(v13563)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v13447))) - 0x1) & 0x2) >> 0x1))
  t123 = (v13731 + v13433)
  t124 = (v13733 >> 0x3f)
  t125 = zext<?>(v13759)
  t126 = concat(extract<63:8>(v13760), (extract<7:0>(v13752) & ((((((((v13610 == 0) ? 0x1 : 0x0) & ((v13622 == 1) ? 0x1 : 0x0)) | ((v13622 == 0) ? 0x1 : 0x0)) + ((((((~(v13521) & ~(v13525)) == 1) ? 0x1 : 0x0) & ((v13572 == 1) ? 0x1 : 0x0)) | (((~(v13559) & ~(v13563)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v13447))) - 0x1) & 0x2) >> 0x1)))
  t127 = (v13771 ^ v13769)
  t128 = (v13773 * v13769)
  t129 = (v13784 >> 0x3c)
  t130 = (v13793 >> 0x20)
  t131 = (v13795 >> (zext<64>(extract<7:0>(v13786)) & 0x3f))
  t132 = concat(extract<63:8>(v13760), ((extract<7:0>(v13752) & ((((((((v13610 == 0) ? 0x1 : 0x0) & ((v13622 == 1) ? 0x1 : 0x0)) | ((v13622 == 0) ? 0x1 : 0x0)) + ((((((~(v13521) & ~(v13525)) == 1) ? 0x1 : 0x0) & ((v13572 == 1) ? 0x1 : 0x0)) | (((~(v13559) & ~(v13563)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v13447))) - 0x1) & 0x2) >> 0x1)) ^ ((((((((v13610 == 0) ? 0x1 : 0x0) & ((v13622 == 1) ? 0x1 : 0x0)) | ((v13622 == 0) ? 0x1 : 0x0)) + ((((((~(v13521) & ~(v13525)) == 1) ? 0x1 : 0x0) & ((v13572 == 1) ? 0x1 : 0x0)) | (((~(v13559) & ~(v13563)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v13447))) - 0x1) & 0x2) >> 0x1)))
  t133 = (v13802 ^ v13780)
  t134 = (v13816 * v13769)
  t135 = (v13829 ^ v13827)
  t136 = (v13831 * v13827)
  t137 = (v13842 >> 0x3c)
  t138 = (v13851 >> 0x20)
  t139 = (v13853 >> (zext<64>(extract<7:0>(v13844)) & 0x3f))
  t140 = (v13860 ^ v13838)
  t141 = (v13867 * v13827)
  t142 = (v13874 ^ v13823)
  t143 = (v13885 ^ v13878)
  t144 = (v13896 ^ v13894)
  t145 = (v13898 * v13894)
  t146 = (v13909 >> 0x3c)
  t147 = (v13918 >> 0x20)
  t148 = (v13920 >> (zext<64>(extract<7:0>(v13911)) & 0x3f))
  t149 = (v13927 ^ v13905)
  t150 = (v13934 * v13894)
  t151 = (v13941 ^ v13823)
  t152 = (v13952 ^ v13945)
  t153 = (v13703 ^ v13961)
  t154 = (v13963 * v13961)
  t155 = (v13974 >> 0x3c)
  t156 = (v13983 >> 0x20)
  t157 = (v13985 >> (zext<64>(extract<7:0>(v13976)) & 0x3f))
  t158 = (v13954 | v13887)
  t159 = (v13992 ^ v13970)
  t160 = (v14006 * v13961)
  t161 = (v14013 ^ v13823)
  t162 = (v14024 ^ v14017)
  t163 = (v14026 | v13999)
  t164 = concat(extract<63:8>(v14033), ((v14038 == 0) ? 0x1 : 0x0))
  t165 = concat(extract<63:8>(v13760), ~(((extract<7:0>(v13752) & ((((((((v13610 == 0) ? 0x1 : 0x0) & ((v13622 == 1) ? 0x1 : 0x0)) | ((v13622 == 0) ? 0x1 : 0x0)) + ((((((~(v13521) & ~(v13525)) == 1) ? 0x1 : 0x0) & ((v13572 == 1) ? 0x1 : 0x0)) | (((~(v13559) & ~(v13563)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v13447))) - 0x1) & 0x2) >> 0x1)) ^ ((((((((v13610 == 0) ? 0x1 : 0x0) & ((v13622 == 1) ? 0x1 : 0x0)) | ((v13622 == 0) ? 0x1 : 0x0)) + ((((((~(v13521) & ~(v13525)) == 1) ? 0x1 : 0x0) & ((v13572 == 1) ? 0x1 : 0x0)) | (((~(v13559) & ~(v13563)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v13447))) - 0x1) & 0x2) >> 0x1))))
  t166 = concat(extract<63:8>(v14033), (((v14038 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v13752) & ((((((((v13610 == 0) ? 0x1 : 0x0) & ((v13622 == 1) ? 0x1 : 0x0)) | ((v13622 == 0) ? 0x1 : 0x0)) + ((((((~(v13521) & ~(v13525)) == 1) ? 0x1 : 0x0) & ((v13572 == 1) ? 0x1 : 0x0)) | (((~(v13559) & ~(v13563)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v13447))) - 0x1) & 0x2) >> 0x1)) ^ ((((((((v13610 == 0) ? 0x1 : 0x0) & ((v13622 == 1) ? 0x1 : 0x0)) | ((v13622 == 0) ? 0x1 : 0x0)) + ((((((~(v13521) & ~(v13525)) == 1) ? 0x1 : 0x0) & ((v13572 == 1) ? 0x1 : 0x0)) | (((~(v13559) & ~(v13563)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v13447))) - 0x1) & 0x2) >> 0x1)))))
  t167 = concat(extract<63:8>(v13752), (extract<7:0>(v13752) & (((v14038 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v13752) & ((((((((v13610 == 0) ? 0x1 : 0x0) & ((v13622 == 1) ? 0x1 : 0x0)) | ((v13622 == 0) ? 0x1 : 0x0)) + ((((((~(v13521) & ~(v13525)) == 1) ? 0x1 : 0x0) & ((v13572 == 1) ? 0x1 : 0x0)) | (((~(v13559) & ~(v13563)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v13447))) - 0x1) & 0x2) >> 0x1)) ^ ((((((((v13610 == 0) ? 0x1 : 0x0) & ((v13622 == 1) ? 0x1 : 0x0)) | ((v13622 == 0) ? 0x1 : 0x0)) + ((((((~(v13521) & ~(v13525)) == 1) ? 0x1 : 0x0) & ((v13572 == 1) ? 0x1 : 0x0)) | (((~(v13559) & ~(v13563)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v13447))) - 0x1) & 0x2) >> 0x1))))))
  t168 = zext<?>(v14253)
  t169 = (v14269 * v14267)
  t170 = (v14716 * v3861)
  t171 = (v14724 ^ v14722)
  t172 = (v14728 * v14722)
  t173 = (v14739 >> 0x3c)
  t174 = (v14748 >> 0x20)
  t175 = (v14750 >> (zext<64>(extract<7:0>(v14741)) & 0x3f))
  t176 = (v14757 ^ v14735)
  t177 = (v14774 * v14722)
  t178 = (v14787 ^ v14785)
  t179 = (v14789 * v14785)
  t180 = (v14800 >> 0x3c)
  t181 = (v14809 >> 0x20)
  t182 = (v14811 >> (zext<64>(extract<7:0>(v14802)) & 0x3f))
  t183 = (v14818 ^ v14796)
  t184 = (v14825 * v14785)
  t185 = (v14840 * v14254)
  t186 = (v14848 + v14842)
  t187 = (v14766 + v14879)
  t188 = (v14910 - v14895)
  t189 = (v14912 + v14920)
  t190 = (v14832 ^ v14781)
  t191 = concat(0x0, ((v14969 == 1) ? 0x1 : 0x0))
  t192 = (v14984 ^ v14980)
  t193 = (v14986 * v14980)
  t194 = (v14997 >> 0x3c)
  t195 = (v15006 >> 0x20)
  t196 = (v15008 >> (zext<64>(extract<7:0>(v14999)) & 0x3f))
  t197 = (v15015 ^ v14993)
  t198 = (v15022 * v14980)
  t199 = (v15029 ^ v14781)
  t200 = concat(0x0, ((v15055 == 1) ? 0x1 : 0x0))
  t201 = (v15068 ^ v15066)
  t202 = (v15081 * v15066)
  t203 = (v15092 >> 0x3c)
  t204 = (v15101 >> 0x20)
  t205 = (v15103 >> (zext<64>(extract<7:0>(v15094)) & 0x3f))
  t206 = (v15110 ^ v15088)
  t207 = (v15117 * v15066)
  t208 = concat(0x0, (((v14969 == 1) ? 0x1 : 0x0) & ((v15055 == 1) ? 0x1 : 0x0)))
  t209 = (v15124 ^ v14781)
  t210 = concat(0x0, ((v15164 == 1) ? 0x1 : 0x0))
  t211 = (v15177 ^ v15175)
  t212 = (v15179 * v15175)
  t213 = (v15190 >> 0x3c)
  t214 = (v15199 >> 0x20)
  t215 = (v15201 >> (zext<64>(extract<7:0>(v15192)) & 0x3f))
  t216 = (v15208 ^ v15186)
  t217 = (v15215 * v15175)
  t218 = (v15222 ^ v14781)
  t219 = (v14879 + v15226)
  t220 = (v15244 - v14895)
  t221 = (v15264 ^ v15262)
  t222 = (v15266 * v15262)
  t223 = (v15277 >> 0x3c)
  t224 = (v15286 >> 0x20)
  t225 = (v15288 >> (zext<64>(extract<7:0>(v15279)) & 0x3f))
  t226 = (v15302 + v15254)
  t227 = (v15295 ^ v15273)
  t228 = (v15312 * v15262)
  t229 = (v15319 ^ v12606)
  t230 = (v15323 + v14879)
  t231 = (v15354 - v14895)
  t232 = (v15386 + v15378)
  t233 = (v15447 + v14879)
  t234 = (v15454 - v14895)
  t235 = (v15518 + v15510)
  t236 = (v15540 + v14271)
  t237 = (v15556 + v14895)
  t238 = (v15641 - v15648)
  t239 = (v15658 + v15650)
  t240 = (v15660 * v15668)
  t241 = (v15674 * v15648)
  t242 = (v15676 - v15670)
  t243 = -(v16188)
  t244 = (v16198 - v15648)
  t245 = (v16180 + v16200)
  t246 = (v16190 - v16218)
  t247 = (v16230 + v16222)
  t248 = (v15692 + v15648)
  t249 = (v15648 * v16242)
  t250 = (v16252 ^ v16248)
  t251 = (v16254 * v16248)
  t252 = (v16265 >> 0x3c)
  t253 = (v16274 >> 0x20)
  t254 = (v16276 >> (zext<64>(extract<7:0>(v16267)) & 0x3f))
  t255 = (v16244 - v15692)
  t256 = (v16250 ^ v16298)
  t257 = (v16300 * v16298)
  t258 = (v16311 >> 0x3c)
  t259 = (v16320 >> 0x20)
  t260 = (v16322 >> (zext<64>(extract<7:0>(v16313)) & 0x3f))
  t261 = (v16283 ^ v16261)
  t262 = (v16336 * v16248)
  t263 = (v16329 ^ v16307)
  t264 = (v16347 * v16298)
  t265 = (v16354 ^ v16343)
  t266 = (v16365 ^ v16358)
  t267 = (v16367 + v16200)
  t268 = (v16240 + v16218)
  t269 = (v16390 - v16218)
  t270 = (v16374 - v16218)
  t271 = (v16454 + v16446)
  t272 = (v16658 - v16656)
  t273 = (v16676 - v16656)
  t274 = concat(extract<63:8>(v16752), ~(v14252))
  t275 = zext<?>(v16757)
  t276 = zext<?>(v16760)
  t277 = (v16790 | v16761)
  t278 = (v16804 * v16750)
  t279 = (v16823 * v16819)
  t280 = (v16825 + v16746)
  t281 = (v16819 * v16742)
  t282 = (v16843 + v16839)
  t283 = (v16900 * v16902)
  t284 = (v16908 * v16902)
  t285 = (v16914 * v16910)
  t286 = (v16916 + v16904)
  t287 = (v16910 * v16898)
  t288 = (v16932 * v16902)
  t289 = (v16928 + v16934)
  t290 = (v17158 | v16761)
  t291 = zext<?>(v17277)
  t292 = zext<?>(v17280)
  t293 = zext<?>(v17288)
  t294 = zext<?>(v17305)
  t295 = concat(extract<63:8>(v17306), (((v12819 == 1) ? 0x1 : 0x0) & ((v12643 == 1) ? 0x1 : 0x0)))
  t296 = concat(extract<63:8>(v17306), ((((v12819 == 1) ? 0x1 : 0x0) & ((v12643 == 1) ? 0x1 : 0x0)) & ((v12728 == 1) ? 0x1 : 0x0)))
  t297 = zext<?>(v17323)
  t298 = (v17504 * v17506)
  t299 = (v17514 * v17506)
  t300 = (v17520 * v17516)
  t301 = (v17522 + v17508)
  t302 = (v17516 * v17502)
  t303 = (v17538 * v17506)
  t304 = (v17534 + v17540)
  t305 = zext<?>(v17577)
  t306 = zext<?>(v17582)
  t307 = (v17624 * v17608)
  t308 = extract<127:64>((zext<?>(v17624) * 0x128))
  t309 = zext<?>(v17635)
  t310 = zext<?>(v17644)
  t311 = zext<?>(v17649)
  t312 = zext<?>(v17670)
  t313 = zext<?>(v17673)
  t314 = zext<?>(v17682)
  t315 = (v17690 >> 0x1f)
  t316 = zext<?>(v17699)
  t317 = zext<?>(v17702)
  t318 = (v17710 >> 0x1f)
  t319 = concat(0x0, (((~(v17728) & ~(v17732)) == 1) ? 0x1 : 0x0))
  t320 = zext<?>(v17736)
  t321 = zext<?>(v17745)
  t322 = zext<?>(v17767)
  t323 = concat(0x0, ((v17784 == 1) ? 0x1 : 0x0))
  t324 = zext<?>(v17792)
  t325 = (v17795 << 0x1f)
  t326 = (v17683 | v17797)
  t327 = (v17811 >> 0x3e)
  t328 = zext<?>(v17820)
  t329 = (v17506 >> 0x3e)
  t330 = concat(extract<63:8>(v17821), (extract<7:0>((v17813 + (v17636 * 0x4))) + extract<7:0>(v17823)))
  t331 = concat(extract<63:8>(v17703), (((~(v17840) & ~(v17844)) == 1) ? 0x1 : 0x0))
  t332 = concat(extract<63:8>(v17737), ((v17853 == 1) ? 0x1 : 0x0))
  t333 = concat(0x0, ((((~(v17728) & ~(v17732)) == 1) ? 0x1 : 0x0) & ((v17853 == 1) ? 0x1 : 0x0)))
  t334 = concat(0x0, (((((~(v17728) & ~(v17732)) == 1) ? 0x1 : 0x0) & ((v17853 == 1) ? 0x1 : 0x0)) | (((~(v17840) & ~(v17844)) == 1) ? 0x1 : 0x0)))
  t335 = concat(0x0, ((((((~(v17728) & ~(v17732)) == 1) ? 0x1 : 0x0) & ((v17853 == 1) ? 0x1 : 0x0)) | (((~(v17840) & ~(v17844)) == 1) ? 0x1 : 0x0)) + (extract<7:0>((v17813 + (v17636 * 0x4))) + extract<7:0>(v17823))))
  t336 = concat(extract<63:8>(v17821), ((v17891 == 1) ? 0x1 : 0x0))
  t337 = concat(0x0, (((v17784 == 1) ? 0x1 : 0x0) & ((v17891 == 1) ? 0x1 : 0x0)))
  t338 = concat(0x0, ((((v17784 == 1) ? 0x1 : 0x0) & ((v17891 == 1) ? 0x1 : 0x0)) + ((((((~(v17728) & ~(v17732)) == 1) ? 0x1 : 0x0) & ((v17853 == 1) ? 0x1 : 0x0)) | (((~(v17840) & ~(v17844)) == 1) ? 0x1 : 0x0)) + (extract<7:0>((v17813 + (v17636 * 0x4))) + extract<7:0>(v17823)))))
  t339 = zext<?>(v17911)
  t340 = (v17912 << 0x3e)
  t341 = (v17804 & v17921)
  t342 = (v17923 | v17914)
  t343 = (v17937 * v17930)
  t344 = (v17943 * v17930)
  t345 = (v17949 * v17951)
  t346 = (v17951 + v17945)
  t347 = (v17953 + v17945)
  t348 = (v17957 * v17512)
  t349 = (v17939 + v17973)
  t350 = (v17965 - v17973)
  t351 = (v18016 * v17630)
  t352 = (v18024 * v14254)
  t353 = -(v18032)
  t354 = extract<63:56>(v2048)
  t355 = extract<55:48>(v2048)
  t356 = extract<47:40>(v2048)
  t357 = extract<39:32>(v2048)
  t358 = extract<31:24>(v2048)
  t359 = extract<23:16>(v2048)
  t360 = extract<15:8>(v2048)
  t361 = extract<63:56>(v2050)
  t362 = extract<55:48>(v2050)
  t363 = extract<47:40>(v2050)
  t364 = extract<39:32>(v2050)
  t365 = extract<31:24>(v2050)
  t366 = extract<23:16>(v2050)
  t367 = extract<15:8>(v2050)
  t368 = extract<63:56>(v2054)
  t369 = extract<55:48>(v2054)
  t370 = extract<47:40>(v2054)
  t371 = extract<39:32>(v2054)
  t372 = extract<31:24>(v2054)
  t373 = extract<23:16>(v2054)
  t374 = extract<15:8>(v2054)
  t375 = extract<63:56>(v2058)
  t376 = extract<55:48>(v2058)
  t377 = extract<47:40>(v2058)
  t378 = extract<39:32>(v2058)
  t379 = extract<31:24>(v2058)
  t380 = extract<23:16>(v2058)
  t381 = extract<15:8>(v2058)
  t382 = extract<63:56>(v2056)
  t383 = extract<55:48>(v2056)
  t384 = extract<47:40>(v2056)
  t385 = extract<39:32>(v2056)
  t386 = extract<31:24>(v2056)
  t387 = extract<23:16>(v2056)
  t388 = extract<15:8>(v2056)
  t389 = extract<63:56>(v2051)
  t390 = extract<55:48>(v2051)
  t391 = extract<47:40>(v2051)
  t392 = extract<39:32>(v2051)
  t393 = extract<31:24>(v2051)
  t394 = extract<23:16>(v2051)
  t395 = extract<15:8>(v2051)
  t396 = extract<63:56>(v2053)
  t397 = extract<55:48>(v2053)
  t398 = extract<47:40>(v2053)
  t399 = extract<39:32>(v2053)
  t400 = extract<31:24>(v2053)
  t401 = extract<23:16>(v2053)
  t402 = extract<15:8>(v2053)
  t403 = extract<63:56>(v2055)
  t404 = extract<55:48>(v2055)
  t405 = extract<47:40>(v2055)
  t406 = extract<39:32>(v2055)
  t407 = extract<31:24>(v2055)
  t408 = extract<23:16>(v2055)
  t409 = extract<15:8>(v2055)
  t410 = extract<63:56>(v2057)
  t411 = extract<55:48>(v2057)
  t412 = extract<47:40>(v2057)
  t413 = extract<39:32>(v2057)
  t414 = extract<31:24>(v2057)
  t415 = extract<23:16>(v2057)
  t416 = extract<15:8>(v2057)
  t417 = extract<63:56>(v2403)
  t418 = extract<55:48>(v2403)
  t419 = extract<47:40>(v2403)
  t420 = extract<39:32>(v2403)
  t421 = extract<31:24>(v2403)
  t422 = extract<23:16>(v2403)
  t423 = extract<15:8>(v2403)
  t424 = extract<63:56>(v2059)
  t425 = extract<55:48>(v2059)
  t426 = extract<47:40>(v2059)
  t427 = extract<39:32>(v2059)
  t428 = extract<31:24>(v2059)
  t429 = extract<23:16>(v2059)
  t430 = extract<15:8>(v2059)
  t431 = extract<63:56>(v2049)
  t432 = extract<55:48>(v2049)
  t433 = extract<47:40>(v2049)
  t434 = extract<39:32>(v2049)
  t435 = extract<31:24>(v2049)
  t436 = extract<23:16>(v2049)
  t437 = extract<15:8>(v2049)
  t438 = extract<63:56>(v3705)
  t439 = extract<55:48>(v3705)
  t440 = extract<47:40>(v3705)
  t441 = extract<39:32>(v3705)
  t442 = extract<31:24>(v3705)
  t443 = extract<23:16>(v3705)
  t444 = extract<15:8>(v3705)
  t445 = extract<63:56>(v3718)
  t446 = extract<55:48>(v3718)
  t447 = extract<47:40>(v3718)
  t448 = extract<39:32>(v3718)
  t449 = extract<31:24>(v3718)
  t450 = extract<23:16>(v3718)
  t451 = extract<15:8>(v3718)
  t452 = extract<63:56>(v3770)
  t453 = extract<55:48>(v3770)
  t454 = extract<47:40>(v3770)
  t455 = extract<39:32>(v3770)
  t456 = extract<31:24>(v3770)
  t457 = extract<23:16>(v3770)
  t458 = extract<15:8>(v3770)
  t459 = extract<63:56>(v3783)
  t460 = extract<55:48>(v3783)
  t461 = extract<47:40>(v3783)
  t462 = extract<39:32>(v3783)
  t463 = extract<31:24>(v3783)
  t464 = extract<23:16>(v3783)
  t465 = extract<15:8>(v3783)
  t466 = extract<63:56>(v3809)
  t467 = extract<55:48>(v3809)
  t468 = extract<47:40>(v3809)
  t469 = extract<39:32>(v3809)
  t470 = extract<31:24>(v3809)
  t471 = extract<23:16>(v3809)
  t472 = extract<15:8>(v3809)
  t473 = extract<63:56>(v3835)
  t474 = extract<55:48>(v3835)
  t475 = extract<47:40>(v3835)
  t476 = extract<39:32>(v3835)
  t477 = extract<31:24>(v3835)
  t478 = extract<23:16>(v3835)
  t479 = extract<15:8>(v3835)
  t480 = extract<63:56>(v3848)
  t481 = extract<55:48>(v3848)
  t482 = extract<47:40>(v3848)
  t483 = extract<39:32>(v3848)
  t484 = extract<31:24>(v3848)
  t485 = extract<23:16>(v3848)
  t486 = extract<15:8>(v3848)
  t487 = extract<63:56>(v3861)
  t488 = extract<55:48>(v3861)
  t489 = extract<47:40>(v3861)
  t490 = extract<39:32>(v3861)
  t491 = extract<31:24>(v3861)
  t492 = extract<23:16>(v3861)
  t493 = extract<15:8>(v3861)
  t494 = extract<63:56>(v3874)
  t495 = extract<55:48>(v3874)
  t496 = extract<47:40>(v3874)
  t497 = extract<39:32>(v3874)
  t498 = extract<31:24>(v3874)
  t499 = extract<23:16>(v3874)
  t500 = extract<15:8>(v3874)
  t501 = extract<63:56>(v3887)
  t502 = extract<55:48>(v3887)
  t503 = extract<47:40>(v3887)
  t504 = extract<39:32>(v3887)
  t505 = extract<31:24>(v3887)
  t506 = extract<23:16>(v3887)
  t507 = extract<15:8>(v3887)
  t508 = extract<63:56>(v3926)
  t509 = extract<55:48>(v3926)
  t510 = extract<47:40>(v3926)
  t511 = extract<39:32>(v3926)
  t512 = extract<31:24>(v3926)
  t513 = extract<23:16>(v3926)
  t514 = extract<15:8>(v3926)
  t515 = extract<31:0>(v11835)
  t516 = (v11839 & 0x7ffffff)
  t517 = extract<31:0>((v11829 + v11835))
  t518 = (v11852 & 0x7ffffff)
  t519 = extract<63:56>(v11829)
  t520 = extract<55:48>(v11829)
  t521 = extract<47:40>(v11829)
  t522 = extract<39:32>(v11829)
  t523 = extract<31:24>(v11829)
  t524 = extract<23:16>(v11829)
  t525 = extract<15:8>(v11829)
  t526 = extract<31:0>(v11887)
  t527 = (v11894 & 0x7ffffff)
  t528 = (v11844 - v11855)
  t529 = (extract<31:0>(v11878) + extract<31:0>(v11922))
  t530 = (extract<31:0>(v11887) + v11924)
  t531 = (extract<31:0>(v11965) + extract<31:0>(v11958))
  t532 = (v11933 & 0x7ffffff)
  t533 = (v11897 - v11981)
  t534 = (v11924 & 0x7ffffff)
  t535 = (extract<31:0>(v12022) & extract<31:0>(v11922))
  t536 = (v12024 | extract<31:0>(v12006))
  t537 = (v12032 + v11972)
  t538 = (v12628 - v12635)
  t539 = ((v12643 == 1) ? 0x1 : 0x0)
  t540 = extract<63:56>(v12606)
  t541 = extract<55:48>(v12606)
  t542 = extract<47:40>(v12606)
  t543 = extract<39:32>(v12606)
  t544 = extract<31:24>(v12606)
  t545 = extract<23:16>(v12606)
  t546 = extract<15:8>(v12606)
  t547 = (v12702 - v12720)
  t548 = ((v12728 == 1) ? 0x1 : 0x0)
  t549 = extract<31:0>(v12730)
  t550 = (v12797 - v12804)
  t551 = ((v12819 == 1) ? 0x1 : 0x0)
  t552 = extract<31:0>(v12821)
  t553 = (((v12728 == 1) ? 0x1 : 0x0) & ((v12643 == 1) ? 0x1 : 0x0))
  t554 = zext<?>(v12977)
  t555 = (v12978 & extract<31:0>(v12821))
  t556 = extract<63:56>(v12982)
  t557 = extract<55:48>(v12982)
  t558 = extract<47:40>(v12982)
  t559 = extract<39:32>(v12982)
  t560 = extract<31:24>(v12981)
  t561 = extract<23:16>(v12981)
  t562 = extract<15:8>(v12981)
  t563 = (0x1 | v12981)
  t564 = extract<31:0>(v13456)
  t565 = (v13465 & 0x7fffffff)
  t566 = extract<31:0>(v13437)
  t567 = (extract<31:0>(v13437) & 0x7fffffff)
  t568 = (v13485 & 0x7fffffff)
  t569 = (v13494 - v13502)
  t570 = extract<31:0>(v13527)
  t571 = (extract<31:0>(v13456) + v13529)
  t572 = (v13538 & 0x7fffffff)
  t573 = (v13468 - v13549)
  t574 = extract<31:0>((v13612 + v13539))
  t575 = (v13614 & 0x7fffffff)
  t576 = ((((((~(v13521) & ~(v13525)) == 1) ? 0x1 : 0x0) & ((v13572 == 1) ? 0x1 : 0x0)) | (((~(v13559) & ~(v13563)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v13447))
  t577 = zext<?>(v13683)
  t578 = extract<63:56>(v13733)
  t579 = extract<55:48>(v13733)
  t580 = extract<47:40>(v13733)
  t581 = extract<39:32>(v13733)
  t582 = extract<31:24>(v13733)
  t583 = extract<23:16>(v13733)
  t584 = extract<15:8>(v13733)
  t585 = extract<31:0>(v13752)
  t586 = zext<?>(v14252)
  t587 = extract<63:56>(v14254)
  t588 = extract<55:48>(v14254)
  t589 = extract<47:40>(v14254)
  t590 = extract<39:32>(v14254)
  t591 = extract<31:24>(v14253)
  t592 = extract<23:16>(v14253)
  t593 = extract<15:8>(v14253)
  t594 = extract<63:56>(v14271)
  t595 = extract<55:48>(v14271)
  t596 = extract<47:40>(v14271)
  t597 = extract<39:32>(v14271)
  t598 = extract<31:24>(v14271)
  t599 = extract<23:16>(v14271)
  t600 = extract<15:8>(v14271)
  t601 = (v14947 - v14954)
  t602 = ((v14969 == 1) ? 0x1 : 0x0)
  t603 = extract<31:0>(v14971)
  t604 = (v15033 - v15040)
  t605 = ((v15055 == 1) ? 0x1 : 0x0)
  t606 = extract<31:0>(v15057)
  t607 = extract<63:56>(v14982)
  t608 = extract<55:48>(v14982)
  t609 = extract<47:40>(v14982)
  t610 = extract<39:32>(v14982)
  t611 = extract<31:24>(v14982)
  t612 = extract<23:16>(v14982)
  t613 = extract<15:8>(v14982)
  t614 = (v15142 - v15149)
  t615 = ((v15164 == 1) ? 0x1 : 0x0)
  t616 = extract<31:0>(v15166)
  t617 = extract<63:56>(v15226)
  t618 = extract<55:48>(v15226)
  t619 = extract<47:40>(v15226)
  t620 = extract<39:32>(v15226)
  t621 = extract<31:24>(v15226)
  t622 = extract<23:16>(v15226)
  t623 = extract<15:8>(v15226)
  t624 = extract<63:56>(v15620)
  t625 = extract<55:48>(v15620)
  t626 = extract<47:40>(v15620)
  t627 = extract<39:32>(v15620)
  t628 = extract<31:24>(v15620)
  t629 = extract<23:16>(v15620)
  t630 = extract<15:8>(v15620)
  t631 = extract<63:56>(v16510)
  t632 = extract<55:48>(v16510)
  t633 = extract<47:40>(v16510)
  t634 = extract<39:32>(v16510)
  t635 = extract<31:24>(v16510)
  t636 = extract<23:16>(v16510)
  t637 = extract<15:8>(v16510)
  t638 = extract<63:56>(v16723)
  t639 = extract<55:48>(v16723)
  t640 = extract<47:40>(v16723)
  t641 = extract<39:32>(v16723)
  t642 = extract<31:24>(v16723)
  t643 = extract<23:16>(v16723)
  t644 = extract<15:8>(v16723)
  t645 = ~(v14252)
  t646 = zext<?>(v16756)
  t647 = (v16757 & 0x1)
  t648 = extract<63:56>(v16797)
  t649 = extract<55:48>(v16797)
  t650 = extract<47:40>(v16797)
  t651 = extract<39:32>(v16797)
  t652 = extract<31:24>(v16797)
  t653 = extract<23:16>(v16797)
  t654 = extract<15:8>(v16797)
  t655 = extract<63:56>(v16879)
  t656 = extract<55:48>(v16879)
  t657 = extract<47:40>(v16879)
  t658 = extract<39:32>(v16879)
  t659 = extract<31:24>(v16879)
  t660 = extract<23:16>(v16879)
  t661 = extract<15:8>(v16879)
  t662 = extract<63:56>(v16950)
  t663 = extract<55:48>(v16950)
  t664 = extract<47:40>(v16950)
  t665 = extract<39:32>(v16950)
  t666 = extract<31:24>(v16950)
  t667 = extract<23:16>(v16950)
  t668 = extract<15:8>(v16950)
  t669 = (v17277 & extract<31:0>(v15166))
  t670 = ((((v12819 == 1) ? 0x1 : 0x0) & ((v12643 == 1) ? 0x1 : 0x0)) & ((v12728 == 1) ? 0x1 : 0x0))
  t671 = zext<?>(v17322)
  t672 = extract<63:56>(v17558)
  t673 = extract<55:48>(v17558)
  t674 = extract<47:40>(v17558)
  t675 = extract<39:32>(v17558)
  t676 = extract<31:24>(v17558)
  t677 = extract<23:16>(v17558)
  t678 = extract<15:8>(v17558)
  t679 = extract<31:0>(v17506)
  t680 = (v17577 & 0x7fffffff)
  t681 = extract<95:64>((zext<?>(v17624) * 0x128))
  t682 = extract<31:0>((v17630 + v17506))
  t683 = (v17644 & 0x7fffffff)
  t684 = extract<63:56>(v17650)
  t685 = extract<55:48>(v17650)
  t686 = extract<47:40>(v17650)
  t687 = extract<39:32>(v17650)
  t688 = extract<31:24>(v17649)
  t689 = extract<23:16>(v17649)
  t690 = extract<15:8>(v17649)
  t691 = (v17670 + 0x28)
  t692 = (v17673 & 0x7fffffff)
  t693 = extract<31:0>(v17692)
  t694 = (v17699 & 0x7fffffff)
  t695 = (v17582 - v17649)
  t696 = (extract<31:0>(v17712) + extract<31:0>(v17734))
  t697 = (extract<31:0>(v17692) + v17736)
  t698 = extract<63:56>(v17746)
  t699 = extract<55:48>(v17746)
  t700 = extract<47:40>(v17746)
  t701 = extract<39:32>(v17746)
  t702 = extract<31:24>(v17745)
  t703 = extract<23:16>(v17745)
  t704 = extract<15:8>(v17745)
  t705 = (v17745 & 0x7fffffff)
  t706 = (v17682 - 0x28)
  t707 = extract<31:0>((v17790 + v17746))
  t708 = extract<31:0>((v17813 + (v17636 * 0x4)))
  t709 = (v17702 - v17767)
  t710 = (v17736 & 0x7fffffff)
  t711 = ((((((~(v17728) & ~(v17732)) == 1) ? 0x1 : 0x0) & ((v17853 == 1) ? 0x1 : 0x0)) | (((~(v17840) & ~(v17844)) == 1) ? 0x1 : 0x0)) + (extract<7:0>((v17813 + (v17636 * 0x4))) + extract<7:0>(v17823)))
  t712 = extract<31:0>(v17871)
  t713 = (v17792 & 0x7fffffff)
  t714 = ((((v17784 == 1) ? 0x1 : 0x0) & ((v17891 == 1) ? 0x1 : 0x0)) + ((((((~(v17728) & ~(v17732)) == 1) ? 0x1 : 0x0) & ((v17853 == 1) ? 0x1 : 0x0)) | (((~(v17840) & ~(v17844)) == 1) ? 0x1 : 0x0)) + (extract<7:0>((v17813 + (v17636 * 0x4))) + extract<7:0>(v17823))))
  t715 = zext<?>(v17910)
  t716 = extract<63:56>(v17997)
  t717 = extract<55:48>(v17997)
  t718 = extract<47:40>(v17997)
  t719 = extract<39:32>(v17997)
  t720 = extract<31:24>(v17997)
  t721 = extract<23:16>(v17997)
  t722 = extract<15:8>(v17997)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141bc2a93: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141847f0b: mov rbp, rsp
    rbp = v2770;

    // 0x141847f0e: sub rsp, 0x500
    rsp = 0x7fff001fe930;

    // 0x141847f1f: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x141847f27: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x141847f4e: mov r8, rax
    r8 = v2826;

    // 0x141847f58: mov rax, rdx
    rax = v2796;

    // 0x141847f5e: mov rcx, r9
    rcx = v2834;

    // 0x141847f84: add r10, rdx
    r10 = v2888;

    // 0x141847f94: mov rcx, r9
    rcx = v2834;

    // 0x141847fae: add r11, rdx
    r11 = v2948;

    // 0x141847fee: mov rcx, rsi
    rcx = v2794;

    // 0x141847ffc: mov rdx, rbx
    rdx = v2792;

    // 0x14184800f: mov rcx, rbx
    rcx = v2792;

    // 0x141848029: mov rcx, rbx
    rcx = v2792;

    // 0x141848049: mov rcx, rbx
    rcx = v2792;

    // 0x141848050: or rcx, rdx
    rcx = v3179;

    // 0x141848053: mov rdx, rsi
    rdx = v2794;

    // 0x141848056: mov r15, rsi
    r15 = v2794;

    // 0x141848079: or rcx, rdx
    rcx = v3235;

    // 0x141848096: or rcx, rdx
    rcx = v3260;

    // 0x141848099: mov rdx, rbx
    rdx = v2792;

    // 0x1418480a0: mov rax, rdx
    rax = v3285;

    // 0x1418480a3: mov r11, rdx
    r11 = v3285;

    // 0x1418480b1: or rax, rcx
    rax = v3276;

    // 0x1418480be: mov r8, rax
    r8 = v3314;

    // 0x1418480c1: xor r8, rdi
    r8 = v3321;

    // 0x1418480c8: mov rcx, r8
    rcx = v3332;

    // 0x1418480cf: mov rdx, r8
    rdx = v3332;

    // 0x1418480e6: mov r9, rax
    r9 = v3314;

    // 0x1418480e9: xor r9, r8
    r9 = v3368;

    // 0x1418480f0: mov rcx, r9
    rcx = v3379;

    // 0x1418480f7: mov r14, r9
    r14 = v3379;

    // 0x14184810c: mov rcx, rbx
    rcx = v2792;

    // 0x14184811f: mov rdi, r11
    rdi = v3294;

    // 0x14184816a: mov rdx, rax
    rdx = v3314;

    // 0x14184816d: xor rdx, r8
    rdx = v3520;

    // 0x141848174: mov rcx, rdx
    rcx = v3542;

    // 0x14184817b: mov rdi, rdx
    rdi = v3542;

    // 0x1418481c9: mov r8, rax
    r8 = v3314;

    // 0x1418481cc: xor r8, rdx
    r8 = v3648;

    // 0x1418481d3: mov rcx, r8
    rcx = v3659;

    // 0x1418481da: mov rdi, r8
    rdi = v3659;

    // 0x1418481e4: movups xmm0, xmmword ptr [r12 + 0xb0]
    zmm0 = 0x0;

    // 0x1418481ed: movups xmm1, xmmword ptr [r12 + 0xd8]
    zmm1 = 0x0;

    // 0x1418481f6: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x141848201: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x14184820d: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x141848237: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x141848243: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x141848252: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x141848261: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x141848270: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x14184827f: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x14184828e: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x14184829d: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x1418482ac: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x1418482bb: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x1418482e8: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141848368: mov rax, rbx
    rax = v2792;

    // 0x141848376: mov rcx, r15
    rcx = v3204;

    // 0x1418483a4: mov rax, qword ptr [rbp - 0x60]
    rax = v2798;

    // 0x1418483b7: mov rcx, r15
    rcx = v4186;

    // 0x1418483ca: mov r11, rcx
    r11 = v4197;

    // 0x1418483cd: mov rcx, rdi
    rcx = v4205;

    // 0x1418483d4: or rdx, rcx
    rdx = v4222;

    // 0x1418483d7: pshufd xmm2, xmm2, 0xee
    zmm2 = 0x0;

    // 0x1418483e8: mov rbx, r13
    rbx = v4249;

    // 0x141848401: mov rcx, r13
    rcx = v4249;

    // 0x141848408: mov rdi, r15
    rdi = v4186;

    // 0x141848446: or rdx, r11
    rdx = v4362;

    // 0x141848449: mov r11, r15
    r11 = v4186;

    // 0x14184845a: mov r11, r13
    r11 = v4249;

    // 0x141848495: or rdx, rax
    rdx = v4479;

    // 0x141848498: mov r8, qword ptr [rbp - 0x18]
    r8 = v3731;

    // 0x14184849c: mov rax, r8
    rax = v4502;

    // 0x1418484ab: mov rax, rdi
    rax = v4523;

    // 0x1418484ae: mov r10, rdi
    r10 = v4523;

    // 0x1418484c9: or rdx, rax
    rdx = v4540;

    // 0x1418484d2: mov rdi, r8
    rdi = v4502;

    // 0x1418484d5: mov rax, r8
    rax = v4502;

    // 0x141848521: or rdx, r10
    rdx = v4669;

    // 0x141848576: or rdx, rax
    rdx = v4809;

    // 0x141848579: mov rax, qword ptr [rbp - 0x38]
    rax = v3744;

    // 0x1418485a9: or rdx, rcx
    rdx = v4864;

    // 0x1418485ac: mov rsi, r13
    rsi = v4249;

    // 0x1418485c0: mov r14, rsi
    r14 = v4887;

    // 0x1418485c3: mov r10, rsi
    r10 = v4887;

    // 0x1418485ce: mov rcx, r15
    rcx = v4186;

    // 0x141848611: or rdx, r8
    rdx = v5016;

    // 0x141848621: mov r15, r10
    r15 = v4919;

    // 0x141848635: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2956;

    // 0x14184866d: or rdx, rax
    rdx = v5137;

    // 0x141848670: mov r10, qword ptr [rbp - 0x28]
    r10 = v2794;

    // 0x141848689: mov rax, rcx
    rax = v5190;

    // 0x14184868c: mov r9, rcx
    r9 = v5190;

    // 0x1418486a0: or rdx, rax
    rdx = v5196;

    // 0x1418486ad: mov r8, r10
    r8 = v5160;

    // 0x1418486fb: or rdx, rdi
    rdx = v5337;

    // 0x14184875b: or rdx, rax
    rdx = v5503;

    // 0x141848768: mov rsi, rdx
    rsi = v5519;

    // 0x14184876b: mov r9, rdx
    r9 = v5519;

    // 0x14184876e: xor rsi, rax
    rsi = v5526;

    // 0x141848775: mov rcx, rsi
    rcx = v5539;

    // 0x14184877c: mov rdx, rsi
    rdx = v5539;

    // 0x141848783: shr rdx, cl
    rdx = v5554;

    // 0x141848797: mov rsi, r9
    rsi = v5530;

    // 0x14184879a: xor rsi, rax
    rsi = v5579;

    // 0x1418487a1: mov rcx, rsi
    rcx = v5590;

    // 0x1418487a8: mov rdi, rsi
    rdi = v5590;

    // 0x1418487f1: mov rsi, r9
    rsi = v5530;

    // 0x1418487f4: xor rsi, rax
    rsi = v5685;

    // 0x1418487fb: mov rcx, rsi
    rcx = v5707;

    // 0x141848802: mov rdi, rsi
    rdi = v5707;

    // 0x141848855: mov rsi, r9
    rsi = v5530;

    // 0x141848858: xor rsi, rax
    rsi = v5822;

    // 0x14184885f: mov rcx, rsi
    rcx = v5833;

    // 0x141848866: mov rdi, rsi
    rdi = v5833;

    // 0x1418488ae: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3731;

    // 0x1418488ca: mov rax, rdx
    rax = v5941;

    // 0x1418488cd: mov r10, rdx
    r10 = v5941;

    // 0x1418488d6: mov r9, rax
    r9 = v5990;

    // 0x141848914: mov r9, r10
    r9 = v5988;

    // 0x141848957: mov r13, r10
    r13 = v5988;

    // 0x141848966: mov r14, qword ptr [rbp - 0x58]
    r14 = v4887;

    // 0x141848989: mov r9, rsi
    r9 = v6280;

    // 0x141848a09: mov rcx, r13
    rcx = v6217;

    // 0x141848a32: mov rcx, r14
    rcx = v6234;

    // 0x141848a45: mov rdi, rcx
    rdi = v6553;

    // 0x141848a68: mov rcx, r14
    rcx = v6234;

    // 0x141848a9c: mov rdi, r14
    rdi = v6234;

    // 0x141848ad2: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2794;

    // 0x141848af2: mov r15, rdx
    r15 = v6817;

    // 0x141848bb6: or r11, rcx
    r11 = v7165;

    // 0x141848bcc: mov r10, r14
    r10 = v6234;

    // 0x141848c04: or r11, rdi
    r11 = v7270;

    // 0x141848c43: or r11, rax
    r11 = v7378;

    // 0x141848c58: mov rax, rcx
    rax = v7427;

    // 0x141848c5b: mov rdi, rcx
    rdi = v7427;

    // 0x141848c6f: or r11, rax
    r11 = v7433;

    // 0x141848cc2: or r11, rsi
    r11 = v7565;

    // 0x141848d1d: or r11, rax
    r11 = v7731;

    // 0x141848d20: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3744;

    // 0x141848d29: mov r14, qword ptr [rbp - 0x90]
    r14 = v4186;

    // 0x141848d3f: mov rax, rcx
    rax = v7786;

    // 0x141848d5a: or r11, rax
    r11 = v7801;

    // 0x141848d61: mov r15, r10
    r15 = v7204;

    // 0x141848dc3: or r11, r9
    r11 = v7955;

    // 0x141848e21: or r11, rax
    r11 = v8111;

    // 0x141848e24: mov r13, qword ptr [rbp - 0x18]
    r13 = v3731;

    // 0x141848e33: mov rax, rcx
    rax = v8153;

    // 0x141848e4e: or r11, rax
    r11 = v8168;

    // 0x141848e91: or r11, rdi
    r11 = v8284;

    // 0x141848ee8: or r11, rax
    r11 = v8441;

    // 0x141848ef5: mov rdx, r11
    rdx = v8457;

    // 0x141848ef8: xor rdx, rax
    rdx = v8464;

    // 0x141848eff: mov rcx, rdx
    rcx = v8475;

    // 0x141848f06: mov r9, rdx
    r9 = v8475;

    // 0x141848f1a: mov rdi, r11
    rdi = v8457;

    // 0x141848f1d: xor rdi, rsi
    rdi = v8504;

    // 0x141848f24: mov rcx, rdi
    rcx = v8515;

    // 0x141848f2b: mov r8, rdi
    r8 = v8515;

    // 0x141848f79: mov rdx, r11
    rdx = v8457;

    // 0x141848f7c: xor rdx, rax
    rdx = v8623;

    // 0x141848f83: mov rcx, rdx
    rcx = v8645;

    // 0x141848f8a: mov rsi, rdx
    rsi = v8645;

    // 0x141848fd3: xor r11, rax
    r11 = v8749;

    // 0x141848fda: mov rcx, r11
    rcx = v8758;

    // 0x141848fe1: mov rsi, r11
    rsi = v8758;

    // 0x141849019: mov rcx, r13
    rcx = v8134;

    // 0x141849029: mov r13, qword ptr [rbp - 0x58]
    r13 = v4887;

    // 0x14184902d: mov rcx, r13
    rcx = v8868;

    // 0x141849043: mov rsi, r13
    rsi = v8868;

    // 0x14184904c: mov r8, rsi
    r8 = v8904;

    // 0x14184905e: mov rcx, r13
    rcx = v8868;

    // 0x1418490a7: mov r12, qword ptr [rbp - 0x28]
    r12 = v2794;

    // 0x1418490cb: mov r9, rax
    r9 = v9127;

    // 0x1418490d5: mov rdi, r12
    rdi = v9078;

    // 0x1418490d8: mov r10, r12
    r10 = v9078;

    // 0x141849135: mov r8, r10
    r8 = v9149;

    // 0x14184918a: mov r11, qword ptr [rbp - 0x38]
    r11 = v3744;

    // 0x141849194: mov r10, r14
    r10 = v7765;

    // 0x1418491a4: mov rsi, rcx
    rsi = v9479;

    // 0x1418491c4: mov r14, r11
    r14 = v9449;

    // 0x1418491cd: mov r11, r10
    r11 = v9460;

    // 0x14184925c: mov rcx, r14
    rcx = v9536;

    // 0x141849268: mov rdx, r10
    rdx = v9460;

    // 0x141849297: mov rcx, r10
    rcx = v9460;

    // 0x1418492cf: mov r8, r10
    r8 = v9460;

    // 0x141849308: mov rcx, r14
    rcx = v9536;

    // 0x141849314: mov rcx, r10
    rcx = v9460;

    // 0x141849327: mov rsi, rcx
    rsi = v10100;

    // 0x14184932a: mov rcx, rdx
    rcx = v10108;

    // 0x141849331: or r12, rcx
    r12 = v10125;

    // 0x141849339: mov rdx, r13
    rdx = v8868;

    // 0x14184937d: or r12, r8
    r12 = v10232;

    // 0x141849380: mov r8, r13
    r8 = v8868;

    // 0x1418493be: or r12, rax
    r12 = v10349;

    // 0x1418493ca: mov rax, rcx
    rax = v10373;

    // 0x1418493cd: mov rsi, rcx
    rsi = v10373;

    // 0x1418493e8: or r12, rax
    r12 = v10390;

    // 0x141849444: or r12, r9
    r12 = v10528;

    // 0x14184949a: or r12, rax
    r12 = v10688;

    // 0x14184949d: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3731;

    // 0x1418494aa: mov r8, r13
    r8 = v8868;

    // 0x1418494d0: or r12, rcx
    r12 = v10741;

    // 0x1418494e0: mov rcx, r13
    rcx = v8868;

    // 0x14184951a: or r12, r8
    r12 = v10860;

    // 0x141849557: or r12, rax
    r12 = v10957;

    // 0x141849564: mov r8, r11
    r8 = v9547;

    // 0x14184958b: or r12, rcx
    r12 = v11017;

    // 0x14184959c: mov rcx, r11
    rcx = v9547;

    // 0x1418495d6: or r12, r8
    r12 = v11136;

    // 0x141849613: or r12, rax
    r12 = v11233;

    // 0x141849620: mov rdx, r12
    rdx = v11249;

    // 0x141849623: xor rdx, rax
    rdx = v11256;

    // 0x14184962a: mov rcx, rdx
    rcx = v11267;

    // 0x141849631: mov rsi, rdx
    rsi = v11267;

    // 0x14184964c: mov rdx, r12
    rdx = v11249;

    // 0x14184964f: xor rdx, rax
    rdx = v11307;

    // 0x141849656: mov rcx, rdx
    rcx = v11318;

    // 0x14184965d: mov rdi, rdx
    rdi = v11318;

    // 0x141849671: mov r8, rsi
    r8 = v11303;

    // 0x1418496a4: mov rdx, r12
    rdx = v11249;

    // 0x1418496a7: xor rdx, rax
    rdx = v11415;

    // 0x1418496ae: mov rcx, rdx
    rcx = v11426;

    // 0x1418496b5: mov rdi, rdx
    rdi = v11426;

    // 0x1418496fd: mov rdx, r12
    rdx = v11249;

    // 0x141849700: xor rdx, rax
    rdx = v11532;

    // 0x141849707: mov rcx, rdx
    rcx = v11543;

    // 0x14184970e: mov rdi, rdx
    rdi = v11543;

    // 0x141849758: mov rcx, qword ptr [rbp - 0x78]
    rcx = v8610;

    // 0x14184976d: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3025;

    // 0x141849771: imul rcx, rax
    rcx = v11681;

    // 0x141849775: mov rdx, rax
    rdx = v11674;

    // 0x14184977c: mov rax, qword ptr [rbp - 0x68]
    rax = v2834;

    // 0x141849780: mov rdi, qword ptr [rbp - 0x98]
    rdi = v2988;

    // 0x14184978d: mov rsi, rcx
    rsi = v11683;

    // 0x141849790: mov rcx, rax
    rcx = v11712;

    // 0x1418497a0: mov r13, qword ptr [rbp - 0x30]
    r13 = v2832;

    // 0x1418497aa: mov r14, qword ptr [rbp - 0x70]
    r14 = v2828;

    // 0x1418497b2: add rdi, rax
    rdi = v11744;

    // 0x1418497d1: sub rcx, rdi
    rcx = v11781;

    // 0x1418497d4: imul rcx, rdx
    rcx = v11783;

    // 0x1418497df: sub rdx, rdi
    rdx = v11795;

    // 0x1418497e5: add rcx, rdi
    rcx = v11791;

    // 0x1418497fa: imul rsi, qword ptr [rbp - 0x140]
    rsi = t1;

    // 0x14184980c: imul r10, qword ptr [rbp - 0xe8]
    r10 = t2;

    // 0x141849814: mov r8d, r10d
    r8 = t3;

    // 0x14184981c: and r8d, edi
    r8 = t4;

    // 0x14184981f: lea eax, [rsi + r10]
    rax = t5;

    // 0x141849823: and eax, edi
    rax = t6;

    // 0x14184982a: mov r11, rsi
    r11 = v11829;

    // 0x141849831: shr r11, 0x1b
    r11 = t7;

    // 0x141849835: mov r9, r10
    r9 = v11835;

    // 0x141849838: shr r9, 0x1b
    r9 = t8;

    // 0x14184983c: mov edi, r9d
    rdi = t9;

    // 0x14184983f: and edi, ebx
    rdi = t10;

    // 0x14184984c: seta bl
    rbx = t11;

    // 0x14184984f: add r11d, ebx
    r11 = t12;

    // 0x141849852: add r9d, r11d
    r9 = t13;

    // 0x141849855: mov r8d, r9d
    r8 = t13;

    // 0x141849858: shl r9, 0x1b
    r9 = t14;

    // 0x14184985c: or rax, r9
    rax = t15;

    // 0x14184985f: shr rsi, 0x36
    rsi = t16;

    // 0x141849863: shr r10, 0x36
    r10 = t17;

    // 0x141849867: add r10d, esi
    r10 = t18;

    // 0x14184986a: and r8d, r15d
    r8 = t19;

    // 0x141849876: seta r9b
    r9 = t20;

    // 0x141849883: sete cl
    rcx = t21;

    // 0x141849886: and ecx, ebx
    rcx = t22;

    // 0x141849888: or ecx, r9d
    rcx = t23;

    // 0x14184988b: add ecx, r10d
    rcx = t24;

    // 0x141849898: and rax, rdx
    rax = t25;

    // 0x14184989b: shl rcx, 0x36
    rcx = t26;

    // 0x1418498a6: sub rax, r10
    rax = t27;

    // 0x1418498a9: add rax, rcx
    rax = t28;

    // 0x1418498b5: mov rax, r13
    rax = v11734;

    // 0x1418498cc: mov r14, qword ptr [rbp - 0x60]
    r14 = v2798;

    // 0x1418498d6: mov r13, rax
    r13 = v12093;

    // 0x1418498e3: mov r9, rbx
    r9 = v12087;

    // 0x1418498e6: xor r9, r8
    r9 = v12122;

    // 0x1418498ed: mov rcx, r9
    rcx = v12133;

    // 0x1418498f4: mov rax, r9
    rax = v12133;

    // 0x141849920: mov r8, rbx
    r8 = v12087;

    // 0x141849923: xor r8, rdx
    r8 = v12194;

    // 0x14184992a: mov rcx, r8
    rcx = v12205;

    // 0x141849931: mov r9, r8
    r9 = v12205;

    // 0x141849942: mov rcx, rsi
    rcx = v12091;

    // 0x14184994f: mov r10, r9
    r10 = v12241;

    // 0x141849974: mov r8, rbx
    r8 = v12087;

    // 0x141849977: mov r15, rbx
    r15 = v12087;

    // 0x141849981: xor r8, rax
    r8 = v12301;

    // 0x141849988: mov rcx, r8
    rcx = v12325;

    // 0x14184998f: mov r9, r8
    r9 = v12325;

    // 0x1418499ce: mov r8, r15
    r8 = v12305;

    // 0x1418499d1: xor r8, rax
    r8 = v12411;

    // 0x1418499d8: mov rcx, r8
    rcx = v12422;

    // 0x1418499df: mov r9, r8
    r9 = v12422;

    // 0x141849a1d: mov rsi, qword ptr [rbp - 0x20]
    rsi = v11829;

    // 0x141849a21: mov r9, rsi
    r9 = v12508;

    // 0x141849a24: xor r9, r8
    r9 = t29;

    // 0x141849a27: imul r9, r8
    r9 = t30;

    // 0x141849a2b: mov rcx, r9
    rcx = v12519;

    // 0x141849a2e: shr rcx, 0x3c
    rcx = t31;

    // 0x141849a32: mov rax, r9
    rax = v12519;

    // 0x141849a35: shr rax, 0x20
    rax = t32;

    // 0x141849a39: shr rax, cl
    rax = t33;

    // 0x141849a3c: xor rax, r9
    rax = t34;

    // 0x141849a49: mov r10, rsi
    r10 = v12508;

    // 0x141849a4c: xor r10, r9
    r10 = t35;

    // 0x141849a4f: imul r10, r9
    r10 = t36;

    // 0x141849a53: mov rcx, r10
    rcx = v12566;

    // 0x141849a56: shr rcx, 0x3c
    rcx = t37;

    // 0x141849a5a: mov r15, r10
    r15 = v12566;

    // 0x141849a5d: shr r15, 0x20
    r15 = t38;

    // 0x141849a61: shr r15, cl
    r15 = t39;

    // 0x141849a64: imul rax, r8
    rax = t40;

    // 0x141849a68: xor r15, r10
    r15 = t41;

    // 0x141849a6b: imul r15, r9
    r15 = t42;

    // 0x141849a76: xor rax, r15
    rax = t43;

    // 0x141849a86: sete dl
    rdx = t44;

    // 0x141849a96: mov r8, rsi
    r8 = v12508;

    // 0x141849a99: xor r8, rax
    r8 = t45;

    // 0x141849a9c: imul r8, rax
    r8 = t46;

    // 0x141849aa0: mov rcx, r8
    rcx = v12662;

    // 0x141849aa3: shr rcx, 0x3c
    rcx = t47;

    // 0x141849aa7: mov r9, r8
    r9 = v12662;

    // 0x141849aaa: shr r9, 0x20
    r9 = t48;

    // 0x141849aae: shr r9, cl
    r9 = t49;

    // 0x141849ab1: xor r9, r8
    r9 = t50;

    // 0x141849ab4: imul r9, rax
    r9 = t51;

    // 0x141849ab8: xor r9, r15
    r9 = t52;

    // 0x141849acf: sete bl
    rbx = t53;

    // 0x141849adf: mov r8, rsi
    r8 = v12508;

    // 0x141849ae2: xor r8, rax
    r8 = t54;

    // 0x141849ae5: imul r8, rax
    r8 = t55;

    // 0x141849ae9: mov rcx, r8
    rcx = v12747;

    // 0x141849aec: shr rcx, 0x3c
    rcx = t56;

    // 0x141849af0: mov r9, r8
    r9 = v12747;

    // 0x141849af3: shr r9, 0x20
    r9 = t57;

    // 0x141849af7: shr r9, cl
    r9 = t58;

    // 0x141849afa: xor r9, r8
    r9 = t59;

    // 0x141849afd: imul r9, rax
    r9 = t60;

    // 0x141849b01: mov eax, ebx
    rax = t61;

    // 0x141849b03: and al, dl
    rax = t62;

    // 0x141849b05: xor r9, r15
    r9 = t63;

    // 0x141849b17: sete dl
    rdx = t64;

    // 0x141849b2a: mov r8, r14
    r8 = v12103;

    // 0x141849b30: mov rsi, r13
    rsi = v12120;

    // 0x141849ba2: mov r13, r8
    r13 = v12832;

    // 0x141849bcf: movzx ecx, al
    rcx = t65;

    // 0x141849bd2: and ecx, edx
    rcx = t66;

    // 0x141849bdb: or esi, ecx
    rsi = t67;

    // 0x141849bdd: mov r11, qword ptr [rbp - 0x68]
    r11 = v12164;

    // 0x141849be1: imul r11, rsi
    r11 = t68;

    // 0x141849be5: imul r15, rsi
    r15 = t69;

    // 0x141849bf3: imul rcx, qword ptr [rbp - 0xf8]
    rcx = t70;

    // 0x141849c02: sub rcx, rdx
    rcx = t71;

    // 0x141849c05: add r9, rcx
    r9 = t72;

    // 0x141849c08: imul r9, rsi
    r9 = t73;

    // 0x141849c0c: add r10, rcx
    r10 = t74;

    // 0x141849c0f: imul r10, rsi
    r10 = t75;

    // 0x141849c13: add r14, rcx
    r14 = t76;

    // 0x141849c16: imul r14, rsi
    r14 = t77;

    // 0x141849c1a: add rbx, rcx
    rbx = t78;

    // 0x141849c1d: imul rbx, rsi
    rbx = t79;

    // 0x141849c21: imul r8, rsi
    r8 = t80;

    // 0x141849c25: imul rsi, rcx
    rsi = t81;

    // 0x141849c29: mov rcx, qword ptr [rbp - 0x18]
    rcx = v12247;

    // 0x141849c2d: add r11, rcx
    r11 = t82;

    // 0x141849c30: add r15, rcx
    r15 = t83;

    // 0x141849c33: add rsi, rcx
    rsi = t84;

    // 0x141849c36: add r9, rcx
    r9 = t85;

    // 0x141849c39: add r10, rcx
    r10 = t86;

    // 0x141849c3c: add r14, rcx
    r14 = t87;

    // 0x141849c3f: add rbx, rcx
    rbx = t88;

    // 0x141849c60: imul rcx, qword ptr [rbp - 0x40]
    rcx = v13169;

    // 0x141849c6f: sub r8, rcx
    r8 = t89;

    // 0x141849cb0: mov rax, qword ptr [rbp - 0x70]
    rax = v2828;

    // 0x141849cb8: add rcx, rdx
    rcx = v13254;

    // 0x141849cc2: mov rcx, rax
    rcx = v13262;

    // 0x141849d2d: mov r10, qword ptr [rbp - 0xd0]
    r10 = v3835;

    // 0x141849d34: mov r8, r10
    r8 = v13433;

    // 0x141849d37: neg r8
    r8 = t90;

    // 0x141849d3a: mov rax, r8
    rax = v13437;

    // 0x141849d3d: shr rax, 0x3e
    rax = t91;

    // 0x141849d41: mov rcx, r8
    rcx = v13437;

    // 0x141849d44: shr rcx, 0x1f
    rcx = t92;

    // 0x141849d4d: mov ebx, ecx
    rbx = t93;

    // 0x141849d4f: and ebx, edx
    rbx = t94;

    // 0x141849d58: add edi, r8d
    rdi = t95;

    // 0x141849d5b: and r8d, edx
    r8 = t96;

    // 0x141849d5e: and edi, edx
    rdi = t97;

    // 0x141849d6a: seta dl
    rdx = t98;

    // 0x141849d6d: add r9d, edx
    r9 = t99;

    // 0x141849d70: add ecx, r9d
    rcx = t100;

    // 0x141849d73: mov r8d, ecx
    r8 = t100;

    // 0x141849d76: and r8d, esi
    r8 = t101;

    // 0x141849d7c: seta bl
    rbx = t102;

    // 0x141849d82: sete r8b
    r8 = t103;

    // 0x141849d86: and dl, r8b
    rdx = t104;

    // 0x141849d89: or dl, bl
    rdx = t105;

    // 0x141849d8b: add dl, al
    rdx = t106;

    // 0x141849d91: setne al
    rax = t107;

    // 0x141849d94: lea ebx, [rax + rcx]
    rbx = t108;

    // 0x141849d9d: setne bl
    rbx = t109;

    // 0x141849da0: sete r9b
    r9 = t110;

    // 0x141849dbe: shl rcx, 0x1f
    rcx = t111;

    // 0x141849dc2: or rdi, rcx
    rdi = t112;

    // 0x141849dc5: and al, r9b
    rax = t113;

    // 0x141849dc8: or al, bl
    rax = t114;

    // 0x141849dca: add al, dl
    rax = t115;

    // 0x141849dcc: movzx ecx, dl
    rcx = t116;

    // 0x141849dcf: shl rcx, 0x3e
    rcx = t117;

    // 0x141849ddd: and rdi, rdx
    rdi = t118;

    // 0x141849de0: or rdi, rcx
    rdi = t119;

    // 0x141849de3: dec al
    rax = t120;

    // 0x141849de5: and al, 2
    rax = t121;

    // 0x141849de7: shr al, 1
    rax = t122;

    // 0x141849de9: mov r15, r13
    r15 = v13639;

    // 0x141849dec: add r15, r10
    r15 = t123;

    // 0x141849df6: shr r15, 0x3f
    r15 = t124;

    // 0x141849dfa: mov ebx, r15d
    rbx = t125;

    // 0x141849dfd: and bl, al
    rbx = t126;

    // 0x141849e09: mov r9, rdi
    r9 = v13703;

    // 0x141849e0c: xor r9, r8
    r9 = t127;

    // 0x141849e0f: imul r9, r8
    r9 = t128;

    // 0x141849e13: mov rcx, r9
    rcx = v13780;

    // 0x141849e16: shr rcx, 0x3c
    rcx = t129;

    // 0x141849e1a: mov rdx, r9
    rdx = v13780;

    // 0x141849e1d: shr rdx, 0x20
    rdx = t130;

    // 0x141849e21: shr rdx, cl
    rdx = t131;

    // 0x141849e24: xor bl, al
    rbx = t132;

    // 0x141849e26: xor rdx, r9
    rdx = t133;

    // 0x141849e29: imul rdx, r8
    rdx = t134;

    // 0x141849e37: mov r8, rdi
    r8 = v13703;

    // 0x141849e3a: xor r8, rax
    r8 = t135;

    // 0x141849e3d: imul r8, rax
    r8 = t136;

    // 0x141849e41: mov rcx, r8
    rcx = v13838;

    // 0x141849e44: shr rcx, 0x3c
    rcx = t137;

    // 0x141849e48: mov r9, r8
    r9 = v13838;

    // 0x141849e4b: shr r9, 0x20
    r9 = t138;

    // 0x141849e4f: shr r9, cl
    r9 = t139;

    // 0x141849e52: xor r9, r8
    r9 = t140;

    // 0x141849e55: imul r9, rax
    r9 = t141;

    // 0x141849e59: xor r9, rdx
    r9 = t142;

    // 0x141849e66: xor rax, r9
    rax = t143;

    // 0x141849e73: mov r9, rdi
    r9 = v13703;

    // 0x141849e76: xor r9, r8
    r9 = t144;

    // 0x141849e79: imul r9, r8
    r9 = t145;

    // 0x141849e7d: mov rcx, r9
    rcx = v13905;

    // 0x141849e80: shr rcx, 0x3c
    rcx = t146;

    // 0x141849e84: mov r14, r9
    r14 = v13905;

    // 0x141849e87: shr r14, 0x20
    r14 = t147;

    // 0x141849e8b: shr r14, cl
    r14 = t148;

    // 0x141849e8e: xor r14, r9
    r14 = t149;

    // 0x141849e91: imul r14, r8
    r14 = t150;

    // 0x141849e95: xor r14, rdx
    r14 = t151;

    // 0x141849ea2: xor r8, r14
    r8 = t152;

    // 0x141849eaf: xor rdi, r9
    rdi = t153;

    // 0x141849eb2: imul rdi, r9
    rdi = t154;

    // 0x141849eb6: mov rcx, rdi
    rcx = v13970;

    // 0x141849eb9: shr rcx, 0x3c
    rcx = t155;

    // 0x141849ebd: mov r14, rdi
    r14 = v13970;

    // 0x141849ec0: shr r14, 0x20
    r14 = t156;

    // 0x141849ec4: shr r14, cl
    r14 = t157;

    // 0x141849ec7: or r8, rax
    r8 = t158;

    // 0x141849eca: xor r14, rdi
    r14 = t159;

    // 0x141849ecd: imul r14, r9
    r14 = t160;

    // 0x141849ed1: xor r14, rdx
    r14 = t161;

    // 0x141849ede: xor rax, r14
    rax = t162;

    // 0x141849ee1: or rax, r8
    rax = t163;

    // 0x141849ee4: setne al
    rax = t164;

    // 0x141849ef1: mov r11, qword ptr [rbp - 0x98]
    r11 = v11768;

    // 0x141849ef8: mov r9, r11
    r9 = v14044;

    // 0x141849efb: xor r9, r10
    r9 = v14042;

    // 0x141849f02: mov rcx, r9
    rcx = v14055;

    // 0x141849f09: mov r8, r9
    r8 = v14055;

    // 0x141849f1d: mov rdi, r11
    rdi = v14044;

    // 0x141849f20: xor rdi, r14
    rdi = v14084;

    // 0x141849f27: mov rcx, rdi
    rcx = v14095;

    // 0x141849f2e: mov rdx, rdi
    rdx = v14095;

    // 0x141849f60: mov r9, r11
    r9 = v14044;

    // 0x141849f63: xor r9, r8
    r9 = v14162;

    // 0x141849f6a: mov rcx, r9
    rcx = v14173;

    // 0x141849f71: mov r10, r9
    r10 = v14173;

    // 0x141849f92: not bl
    rbx = t165;

    // 0x141849f94: and al, bl
    rax = t166;

    // 0x141849f96: and r15b, al
    r15 = t167;

    // 0x141849f9c: movzx esi, r15b
    rsi = t168;

    // 0x141849fae: mov r8, rsi
    r8 = v14254;

    // 0x141849fb1: imul r8, rax
    r8 = t169;

    // 0x141849fce: mov r8, r11
    r8 = v14044;

    // 0x141849fd1: xor r8, rdi
    r8 = v14302;

    // 0x141849fd8: mov rcx, r8
    rcx = v14313;

    // 0x141849fdf: mov r9, r8
    r9 = v14313;

    // 0x14184a017: xor r11, rax
    r11 = v14381;

    // 0x14184a01e: mov rcx, r11
    rcx = v14390;

    // 0x14184a025: mov r10, r11
    r10 = v14390;

    // 0x14184a040: mov rsi, qword ptr [rbp - 0x128]
    rsi = v3314;

    // 0x14184a047: xor rsi, rdi
    rsi = v14430;

    // 0x14184a04e: mov rcx, rsi
    rcx = v14441;

    // 0x14184a055: mov rax, rsi
    rax = v14441;

    // 0x14184a081: mov rsi, qword ptr [rbp - 0x1c0]
    rsi = v5530;

    // 0x14184a088: xor rsi, rdi
    rsi = v14506;

    // 0x14184a08f: mov rcx, rsi
    rcx = v14517;

    // 0x14184a096: mov rdx, rsi
    rdx = v14517;

    // 0x14184a0b1: mov rsi, qword ptr [rbp - 0x1b0]
    rsi = v8457;

    // 0x14184a0b8: xor rsi, r9
    rsi = v14557;

    // 0x14184a0bf: mov rcx, rsi
    rcx = v14568;

    // 0x14184a0c6: mov rbx, rsi
    rbx = v14568;

    // 0x14184a0e1: xor r12, r8
    r12 = v14604;

    // 0x14184a0e8: mov rcx, r12
    rcx = v14613;

    // 0x14184a0ef: mov rdi, r12
    rdi = v14613;

    // 0x14184a131: imul rcx, qword ptr [rbp - 0x88]
    rcx = t170;

    // 0x14184a143: mov rsi, rcx
    rsi = v14718;

    // 0x14184a146: mov r11, rcx
    r11 = v14718;

    // 0x14184a149: xor rsi, rax
    rsi = t171;

    // 0x14184a14c: imul rsi, rax
    rsi = t172;

    // 0x14184a150: mov rcx, rsi
    rcx = v14735;

    // 0x14184a153: shr rcx, 0x3c
    rcx = t173;

    // 0x14184a157: mov r14, rsi
    r14 = v14735;

    // 0x14184a15a: shr r14, 0x20
    r14 = t174;

    // 0x14184a15e: shr r14, cl
    r14 = t175;

    // 0x14184a16e: xor r14, rsi
    r14 = t176;

    // 0x14184a171: imul r14, rax
    r14 = t177;

    // 0x14184a17f: mov rsi, r11
    rsi = v14726;

    // 0x14184a182: xor rsi, rax
    rsi = t178;

    // 0x14184a185: imul rsi, rax
    rsi = t179;

    // 0x14184a189: mov rcx, rsi
    rcx = v14796;

    // 0x14184a18c: shr rcx, 0x3c
    rcx = t180;

    // 0x14184a190: mov rdi, rsi
    rdi = v14796;

    // 0x14184a193: shr rdi, 0x20
    rdi = t181;

    // 0x14184a197: shr rdi, cl
    rdi = t182;

    // 0x14184a19a: xor rdi, rsi
    rdi = t183;

    // 0x14184a19d: imul rdi, rax
    rdi = t184;

    // 0x14184a1b4: imul r8, qword ptr [rbp - 0x18]
    r8 = t185;

    // 0x14184a1c6: add r13, r8
    r13 = t186;

    // 0x14184a1d1: sub r8, r13
    r8 = v14842;

    // 0x14184a1d4: add rdx, r8
    rdx = t187;

    // 0x14184a1d7: imul rdx, qword ptr [rbp - 0x40]
    rdx = v14887;

    // 0x14184a1dc: mov rsi, qword ptr [rbp - 0x70]
    rsi = v2828;

    // 0x14184a1e5: mov rax, r8
    rax = v14879;

    // 0x14184a1e8: sub rax, rdx
    rax = t188;

    // 0x14184a1f5: add rax, r9
    rax = t189;

    // 0x14184a203: xor rdi, r14
    rdi = t190;

    // 0x14184a215: sete bl
    rbx = t191;

    // 0x14184a228: mov r9, r11
    r9 = v14726;

    // 0x14184a22b: mov r10, r11
    r10 = v14726;

    // 0x14184a22e: xor r10, rdi
    r10 = t192;

    // 0x14184a231: imul r10, rdi
    r10 = t193;

    // 0x14184a235: mov rcx, r10
    rcx = v14993;

    // 0x14184a238: shr rcx, 0x3c
    rcx = t194;

    // 0x14184a23c: mov r11, r10
    r11 = v14993;

    // 0x14184a23f: shr r11, 0x20
    r11 = t195;

    // 0x14184a243: shr r11, cl
    r11 = t196;

    // 0x14184a246: xor r11, r10
    r11 = t197;

    // 0x14184a249: imul r11, rdi
    r11 = t198;

    // 0x14184a24d: xor r11, r14
    r11 = t199;

    // 0x14184a25f: sete dil
    rdi = t200;

    // 0x14184a273: mov r11, r9
    r11 = v14982;

    // 0x14184a27d: xor r11, r10
    r11 = t201;

    // 0x14184a280: imul r11, r10
    r11 = t202;

    // 0x14184a284: mov rcx, r11
    rcx = v15088;

    // 0x14184a287: shr rcx, 0x3c
    rcx = t203;

    // 0x14184a28b: mov r12, r11
    r12 = v15088;

    // 0x14184a28e: shr r12, 0x20
    r12 = t204;

    // 0x14184a292: shr r12, cl
    r12 = t205;

    // 0x14184a295: xor r12, r11
    r12 = t206;

    // 0x14184a298: imul r12, r10
    r12 = t207;

    // 0x14184a29c: and bl, dil
    rbx = t208;

    // 0x14184a2a2: xor r12, r14
    r12 = t209;

    // 0x14184a2b4: sete dil
    rdi = t210;

    // 0x14184a2c8: mov r11, r9
    r11 = v14982;

    // 0x14184a2cb: xor r11, r10
    r11 = t211;

    // 0x14184a2ce: imul r11, r10
    r11 = t212;

    // 0x14184a2d2: mov rcx, r11
    rcx = v15186;

    // 0x14184a2d5: shr rcx, 0x3c
    rcx = t213;

    // 0x14184a2d9: mov r12, r11
    r12 = v15186;

    // 0x14184a2dc: shr r12, 0x20
    r12 = t214;

    // 0x14184a2e0: shr r12, cl
    r12 = t215;

    // 0x14184a2e3: xor r12, r11
    r12 = t216;

    // 0x14184a2e6: imul r12, r10
    r12 = t217;

    // 0x14184a2ea: xor r12, r14
    r12 = t218;

    // 0x14184a2f4: lea r11, [r8 + r12]
    r11 = t219;

    // 0x14184a2f8: sub r11, rdx
    r11 = t220;

    // 0x14184a2fb: sub r11, rax
    r11 = v15246;

    // 0x14184a308: mov r14, qword ptr [rbp - 0x20]
    r14 = v11829;

    // 0x14184a30c: xor r14, r9
    r14 = t221;

    // 0x14184a30f: imul r14, r9
    r14 = t222;

    // 0x14184a313: mov rcx, r14
    rcx = v15273;

    // 0x14184a316: shr rcx, 0x3c
    rcx = t223;

    // 0x14184a31a: mov r12, r14
    r12 = v15273;

    // 0x14184a31d: shr r12, 0x20
    r12 = t224;

    // 0x14184a321: shr r12, cl
    r12 = t225;

    // 0x14184a32e: add r10, r11
    r10 = t226;

    // 0x14184a331: xor r12, r14
    r12 = t227;

    // 0x14184a334: imul r12, r9
    r12 = t228;

    // 0x14184a338: xor r12, qword ptr [rbp - 0x198]
    r12 = t229;

    // 0x14184a34f: add r12, r8
    r12 = t230;

    // 0x14184a352: sub r12, rdx
    r12 = t231;

    // 0x14184a355: sub r12, rax
    r12 = v15362;

    // 0x14184a358: sub r12, r10
    r12 = v15370;

    // 0x14184a365: add r11, r12
    r11 = t232;

    // 0x14184a372: mov rdi, qword ptr [rbp - 0x1a8]
    rdi = v12087;

    // 0x14184a379: xor rdi, rbx
    rdi = v15396;

    // 0x14184a380: mov rcx, rdi
    rcx = v15407;

    // 0x14184a387: mov r14, rdi
    r14 = v15407;

    // 0x14184a39f: add r14, r8
    r14 = t233;

    // 0x14184a3a2: mov rcx, qword ptr [rbp - 0x50]
    rcx = v12982;

    // 0x14184a3b0: sub r14, rdx
    r14 = t234;

    // 0x14184a3b3: sub r14, rax
    r14 = v15486;

    // 0x14184a3b6: sub r14, r10
    r14 = v15494;

    // 0x14184a3b9: sub r14, r11
    r14 = v15502;

    // 0x14184a3c6: add rcx, r14
    rcx = t235;

    // 0x14184a3c9: mov r8, qword ptr [rbp - 0x340]
    r8 = v3692;

    // 0x14184a3e4: add r8, qword ptr [rbp - 0x190]
    r8 = t236;

    // 0x14184a3eb: add r8, r13
    r8 = v15548;

    // 0x14184a3ee: add r8, rdx
    r8 = t237;

    // 0x14184a3f1: add r8, rax
    r8 = v15564;

    // 0x14184a3f4: add r8, r10
    r8 = v15572;

    // 0x14184a3f7: add r8, r11
    r8 = v15580;

    // 0x14184a3fa: mov rax, qword ptr [rbp - 0x38]
    rax = v12610;

    // 0x14184a408: add r8, rcx
    r8 = v15588;

    // 0x14184a420: mov r13, qword ptr [rbp - 0x140]
    r13 = v3705;

    // 0x14184a427: sub rax, r13
    rax = t238;

    // 0x14184a434: add rcx, rax
    rcx = t239;

    // 0x14184a437: mov rdi, qword ptr [rbp - 0x18]
    rdi = v14254;

    // 0x14184a43b: imul rcx, rdi
    rcx = t240;

    // 0x14184a449: imul rax, r13
    rax = t241;

    // 0x14184a44d: sub rax, rcx
    rax = t242;

    // 0x14184a454: add rax, rcx
    rax = v15670;

    // 0x14184a457: mov r8, qword ptr [rbp - 0x98]
    r8 = v11768;

    // 0x14184a480: mov r15, r10
    r15 = v15750;

    // 0x14184a483: mov r11, r8
    r11 = v15700;

    // 0x14184a497: mov r10, r8
    r10 = v15700;

    // 0x14184a4af: mov r14, r8
    r14 = v15700;

    // 0x14184a59e: add rdx, rcx
    rdx = v16173;

    // 0x14184a5a1: mov rcx, rax
    rcx = v15692;

    // 0x14184a5a4: neg rcx
    rcx = t243;

    // 0x14184a5a7: mov r8, rcx
    r8 = v16190;

    // 0x14184a5aa: sub r8, r13
    r8 = t244;

    // 0x14184a5ad: add rdx, r8
    rdx = t245;

    // 0x14184a5b0: mov r12, qword ptr [rbp - 0x40]
    r12 = v11674;

    // 0x14184a5b4: imul rdx, r12
    rdx = v16208;

    // 0x14184a5b8: sub rcx, rdx
    rcx = t246;

    // 0x14184a5c5: add r10, rcx
    r10 = t247;

    // 0x14184a5c8: lea rsi, [rax + r13]
    rsi = t248;

    // 0x14184a5d6: imul r13, rcx
    r13 = t249;

    // 0x14184a5e4: mov r9, qword ptr [rbp - 0x20]
    r9 = v11829;

    // 0x14184a5e8: mov r14, r9
    r14 = v16250;

    // 0x14184a5eb: xor r14, r11
    r14 = t250;

    // 0x14184a5ee: imul r14, r11
    r14 = t251;

    // 0x14184a5f2: mov rcx, r14
    rcx = v16261;

    // 0x14184a5f5: shr rcx, 0x3c
    rcx = t252;

    // 0x14184a5f9: mov rbx, r14
    rbx = v16261;

    // 0x14184a5fc: shr rbx, 0x20
    rbx = t253;

    // 0x14184a600: shr rbx, cl
    rbx = t254;

    // 0x14184a603: sub r13, rax
    r13 = t255;

    // 0x14184a610: xor r9, rax
    r9 = t256;

    // 0x14184a613: imul r9, rax
    r9 = t257;

    // 0x14184a617: mov rcx, r9
    rcx = v16307;

    // 0x14184a61a: shr rcx, 0x3c
    rcx = t258;

    // 0x14184a61e: mov r15, r9
    r15 = v16307;

    // 0x14184a621: shr r15, 0x20
    r15 = t259;

    // 0x14184a625: shr r15, cl
    r15 = t260;

    // 0x14184a628: xor rbx, r14
    rbx = t261;

    // 0x14184a62b: imul rbx, r11
    rbx = t262;

    // 0x14184a62f: xor r15, r9
    r15 = t263;

    // 0x14184a632: imul r15, rax
    r15 = t264;

    // 0x14184a636: xor r15, rbx
    r15 = t265;

    // 0x14184a643: xor rax, r15
    rax = t266;

    // 0x14184a646: add rax, r8
    rax = t267;

    // 0x14184a649: add rsi, rdx
    rsi = t268;

    // 0x14184a64c: mov r11, r13
    r11 = v16290;

    // 0x14184a64f: sub r11, rdx
    r11 = t269;

    // 0x14184a652: sub rax, rdx
    rax = t270;

    // 0x14184a655: mov r8, qword ptr [rbp - 0x58]
    r8 = v14930;

    // 0x14184a65d: add rsi, r10
    rsi = v16382;

    // 0x14184a660: sub r11, r10
    r11 = v16392;

    // 0x14184a663: sub rax, r10
    rax = v16400;

    // 0x14184a666: mov rcx, r11
    rcx = v16422;

    // 0x14184a669: mov r13, qword ptr [rbp - 0x110]
    r13 = v15332;

    // 0x14184a674: sub rax, rcx
    rax = v16430;

    // 0x14184a681: add rdx, rax
    rdx = t271;

    // 0x14184a684: add rsi, rcx
    rsi = v16414;

    // 0x14184a687: mov rax, r11
    rax = v16422;

    // 0x14184a68a: sub rax, rcx
    rax = v16472;

    // 0x14184a68d: mov r9, qword ptr [rbp - 0x50]
    r9 = v15464;

    // 0x14184a695: add rsi, rdx
    rsi = v16464;

    // 0x14184a698: sub rax, rdx
    rax = v16474;

    // 0x14184a69b: mov r10, qword ptr [rbp - 0x38]
    r10 = v15598;

    // 0x14184a6a3: add rax, rsi
    rax = v16488;

    // 0x14184a6ad: mov rax, r13
    rax = v16440;

    // 0x14184a6b0: or rax, r8
    rax = v16408;

    // 0x14184a6b3: mov rcx, qword ptr [rbp - 0x150]
    rcx = v4022;

    // 0x14184a6ba: or rcx, rax
    rcx = v16531;

    // 0x14184a6bd: mov rax, qword ptr [rbp - 0x1e8]
    rax = v3496;

    // 0x14184a6c4: or rax, qword ptr [rbp - 0x1e0]
    rax = v3624;

    // 0x14184a6cb: or rax, rcx
    rax = v16540;

    // 0x14184a6ce: mov rcx, qword ptr [rbp - 0x148]
    rcx = v5661;

    // 0x14184a6d5: or rcx, rax
    rcx = v16556;

    // 0x14184a6d8: mov rax, qword ptr [rbp - 0x3c0]
    rax = v5897;

    // 0x14184a6df: or rax, qword ptr [rbp - 0x3c8]
    rax = v5798;

    // 0x14184a6e6: or rax, rcx
    rax = v16565;

    // 0x14184a6e9: mov rdx, qword ptr [rbp - 0x380]
    rdx = v8829;

    // 0x14184a6f0: or rdx, qword ptr [rbp - 0x398]
    rdx = v8597;

    // 0x14184a6f7: mov rsi, qword ptr [rbp - 0x378]
    rsi = v11391;

    // 0x14184a6fe: or rsi, rax
    rsi = v16581;

    // 0x14184a701: mov rcx, qword ptr [rbp - 0x90]
    rcx = v11607;

    // 0x14184a708: or rcx, qword ptr [rbp - 0x370]
    rcx = v11508;

    // 0x14184a70f: or rcx, rsi
    rcx = v16599;

    // 0x14184a712: or rcx, rdx
    rcx = v16590;

    // 0x14184a715: or rcx, qword ptr [rbp - 0x390]
    rcx = v8727;

    // 0x14184a723: mov rax, r10
    rax = v16504;

    // 0x14184a726: or rax, r9
    rax = v16482;

    // 0x14184a729: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3861;

    // 0x14184a730: mov r10, qword ptr [rbp - 0x1f0]
    r10 = v3718;

    // 0x14184a737: sub r10, rdx
    r10 = t272;

    // 0x14184a748: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3757;

    // 0x14184a753: sub rcx, rdx
    rcx = t273;

    // 0x14184a756: sub rcx, r10
    rcx = v16680;

    // 0x14184a759: add r10, rdx
    r10 = v16656;

    // 0x14184a75c: mov r11, r10
    r11 = v16696;

    // 0x14184a763: mov r10, rax
    r10 = v16649;

    // 0x14184a76a: add rcx, r11
    rcx = v16704;

    // 0x14184a786: mov r11, rsi
    r11 = v16674;

    // 0x14184a789: mov edx, edi
    rdx = t168;

    // 0x14184a78b: not dl
    rdx = t274;

    // 0x14184a78d: movzx esi, dl
    rsi = t275;

    // 0x14184a790: and esi, 1
    rsi = t276;

    // 0x14184a793: or r12, r8
    r12 = v16216;

    // 0x14184a79d: mov rdx, r12
    rdx = v16768;

    // 0x14184a7a0: mov r9, qword ptr [rbp - 0x30]
    r9 = v14374;

    // 0x14184a7a4: or rdx, r9
    rdx = v16786;

    // 0x14184a7a7: or rdx, rsi
    rdx = t277;

    // 0x14184a7aa: mov r8, rdx
    r8 = v16797;

    // 0x14184a7ad: mov rdi, rdx
    rdi = v16797;

    // 0x14184a7b4: imul r8, r11
    r8 = t278;

    // 0x14184a7c2: imul rdx, r8
    rdx = t279;

    // 0x14184a7c6: add rdx, rcx
    rdx = t280;

    // 0x14184a7d7: imul r8, rax
    r8 = t281;

    // 0x14184a7db: add r8, rcx
    r8 = t282;

    // 0x14184a7de: or r10, r13
    r10 = v16440;

    // 0x14184a7e5: mov r11, r10
    r11 = v16855;

    // 0x14184a7ef: add r8, rdx
    r8 = v16829;

    // 0x14184a807: mov r10, qword ptr [rbp - 0x2b0]
    r10 = v3770;

    // 0x14184a80e: imul rcx, r10
    rcx = t283;

    // 0x14184a812: mov r8, rdi
    r8 = v16806;

    // 0x14184a815: imul r8, r10
    r8 = t284;

    // 0x14184a823: imul rdx, r8
    rdx = t285;

    // 0x14184a827: add rdx, rcx
    rdx = t286;

    // 0x14184a82a: imul r8, rax
    r8 = t287;

    // 0x14184a838: imul rax, r10
    rax = t288;

    // 0x14184a83c: add r8, rax
    r8 = t289;

    // 0x14184a843: add r8, rdx
    r8 = v16920;

    // 0x14184a857: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2794;

    // 0x14184a85b: mov rax, rcx
    rax = v16971;

    // 0x14184a872: mov rax, rcx
    rax = v16971;

    // 0x14184a879: add rdx, rax
    rdx = v16995;

    // 0x14184a87c: mov r10, qword ptr [rbp - 0x208]
    r10 = v2792;

    // 0x14184a887: add r8, rdx
    r8 = v16999;

    // 0x14184a8d5: mov rdx, qword ptr [rbp - 0x78]
    rdx = v8610;

    // 0x14184a8df: mov r12, qword ptr [rbp - 0x60]
    r12 = v2798;

    // 0x14184a8e6: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2828;

    // 0x14184a8f0: mov rax, r9
    rax = v16788;

    // 0x14184a8f3: or rax, rbx
    rax = v17131;

    // 0x14184a8f6: or rax, rdx
    rax = v17107;

    // 0x14184a8f9: or rax, rsi
    rax = t290;

    // 0x14184a8fc: mov rbx, rax
    rbx = v17165;

    // 0x14184a903: mov r9, r10
    r9 = v17007;

    // 0x14184a909: mov r10, rax
    r10 = v17180;

    // 0x14184a90c: mov rsi, rdx
    rsi = v17181;

    // 0x14184a90f: add rsi, rbx
    rsi = v17174;

    // 0x14184a91c: mov rbx, rsi
    rbx = v17189;

    // 0x14184a934: mov r15, rax
    r15 = v17211;

    // 0x14184a937: mov r14, rdx
    r14 = v17212;

    // 0x14184a93a: add r14, r13
    r14 = v17207;

    // 0x14184a93d: add r14, rbx
    r14 = v17201;

    // 0x14184a940: add r15, qword ptr [rbp - 0x148]
    r15 = v16975;

    // 0x14184a960: mov ebx, dword ptr [rbp - 0x218]
    rbx = t291;

    // 0x14184a966: and ebx, dword ptr [rbp - 0x214]
    rbx = t292;

    // 0x14184a96c: mov eax, dword ptr [rbp - 0x21c]
    rax = t293;

    // 0x14184a976: mov eax, dword ptr [rbp - 0x220]
    rax = t294;

    // 0x14184a97c: and al, byte ptr [rbp - 1]
    rax = t295;

    // 0x14184a97f: and al, byte ptr [rbp - 2]
    rax = t296;

    // 0x14184a982: movzx eax, al
    rax = t297;

    // 0x14184a98b: mov rbx, rax
    rbx = v17340;

    // 0x14184a9a6: mov rax, rcx
    rax = v16971;

    // 0x14184a9ac: mov rcx, rax
    rcx = v17359;

    // 0x14184a9af: add rdx, r8
    rdx = v17351;

    // 0x14184a9b6: add rdi, rdx
    rdi = v17366;

    // 0x14184a9cb: mov rax, r10
    rax = v17185;

    // 0x14184a9d1: mov r8, rdx
    r8 = v17399;

    // 0x14184a9d4: add r8, r11
    r8 = v17392;

    // 0x14184a9d7: add r8, rsi
    r8 = v17388;

    // 0x14184a9da: add rax, rcx
    rax = v17364;

    // 0x14184a9eb: or rdx, r8
    rdx = v17448;

    // 0x14184a9ee: add rax, r15
    rax = v17236;

    // 0x14184aa10: mov r8, qword ptr [rbp - 0x180]
    r8 = v3783;

    // 0x14184aa17: imul rcx, r8
    rcx = t298;

    // 0x14184aa1b: mov r14, qword ptr [rbp - 0x20]
    r14 = v16797;

    // 0x14184aa1f: mov rsi, r14
    rsi = v17512;

    // 0x14184aa22: imul rsi, r8
    rsi = t299;

    // 0x14184aa30: imul rdx, rsi
    rdx = t300;

    // 0x14184aa34: add rdx, rcx
    rdx = t301;

    // 0x14184aa37: imul rsi, rax
    rsi = t302;

    // 0x14184aa45: imul rax, r8
    rax = t303;

    // 0x14184aa49: add rsi, rax
    rsi = t304;

    // 0x14184aa4c: mov r13, qword ptr [rbp - 0xc8]
    r13 = v16855;

    // 0x14184aa57: add rsi, rdx
    rsi = v17526;

    // 0x14184aa61: mov edi, r8d
    rdi = t305;

    // 0x14184aa69: and edi, eax
    rdi = t306;

    // 0x14184aa8b: mov rax, qword ptr [rbp - 0x368]
    rax = v13733;

    // 0x14184aa95: mul rdx
    rax = t307;
    rdx = t308;

    // 0x14184aa98: add edx, ecx
    rdx = t309;

    // 0x14184aa9a: lea ecx, [rax + r8]
    rcx = t310;

    // 0x14184aaa3: and ecx, esi
    rcx = t311;

    // 0x14184aaa5: mov r10, rcx
    r10 = v17650;

    // 0x14184aaaf: lea ecx, [rax + r8]
    rcx = t312;

    // 0x14184aab3: add ecx, 0x28
    rcx = t313;

    // 0x14184aab6: and ecx, esi
    rcx = t314;

    // 0x14184aab8: mov r15, r8
    r15 = v17506;

    // 0x14184aabb: shr r15, 0x1f
    r15 = t315;

    // 0x14184aabf: mov ebx, r15d
    rbx = t316;

    // 0x14184aac2: and ebx, esi
    rbx = t317;

    // 0x14184aac4: mov r9, rax
    r9 = v17630;

    // 0x14184aac7: shr r9, 0x1f
    r9 = t318;

    // 0x14184aad1: seta r12b
    r12 = t319;

    // 0x14184aad5: add r9d, r12d
    r9 = t320;

    // 0x14184aad8: add r15d, r9d
    r15 = t321;

    // 0x14184aadb: mov r11d, r15d
    r11 = t321;

    // 0x14184aae5: and r11d, esi
    r11 = t322;

    // 0x14184aaed: setb dil
    rdi = t323;

    // 0x14184aaf1: lea r10d, [rdi + r15]
    r10 = t324;

    // 0x14184aaf5: mov r15, r10
    r15 = v17793;

    // 0x14184aaf8: shl r15, 0x1f
    r15 = t325;

    // 0x14184aafc: or rcx, r15
    rcx = t326;

    // 0x14184aaff: mov r15, rax
    r15 = v17630;

    // 0x14184ab02: shr r15, 0x3e
    r15 = t327;

    // 0x14184ab06: lea edx, [r15 + rdx*4]
    rdx = t328;

    // 0x14184ab0a: shr r8, 0x3e
    r8 = t329;

    // 0x14184ab0e: add dl, r8b
    rdx = t330;

    // 0x14184ab14: seta bl
    rbx = t331;

    // 0x14184ab1e: sete r9b
    r9 = t332;

    // 0x14184ab22: and r12b, r9b
    r12 = t333;

    // 0x14184ab25: or r12b, bl
    r12 = t334;

    // 0x14184ab28: add r12b, dl
    r12 = t335;

    // 0x14184ab36: sete dl
    rdx = t336;

    // 0x14184ab39: and dil, dl
    rdi = t337;

    // 0x14184ab3c: add dil, r12b
    rdi = t338;

    // 0x14184ab3f: movzx edx, dil
    rdx = t339;

    // 0x14184ab43: shl rdx, 0x3e
    rdx = t340;

    // 0x14184ab51: and rcx, rsi
    rcx = t341;

    // 0x14184ab54: or rcx, rdx
    rcx = t342;

    // 0x14184ab61: imul rdx, rcx
    rdx = t343;

    // 0x14184ab6f: imul rdi, rcx
    rdi = t344;

    // 0x14184ab7d: mov rcx, qword ptr [rbp - 0x1c8]
    rcx = v3809;

    // 0x14184ab84: imul rsi, rcx
    rsi = t345;

    // 0x14184ab88: add rcx, rdi
    rcx = t346;

    // 0x14184ab8b: add rsi, rdi
    rsi = t347;

    // 0x14184ab8e: imul rcx, r14
    rcx = t348;

    // 0x14184ab92: add rdx, rcx
    rdx = t349;

    // 0x14184ab95: sub rsi, rcx
    rsi = t350;

    // 0x14184ab9c: add rsi, rdx
    rsi = v17977;

    // 0x14184abb0: imul rcx, rax
    rcx = t351;

    // 0x14184abb4: mov rax, qword ptr [rbp - 0xd8]
    rax = v3822;

    // 0x14184abbb: sub rcx, rax
    rcx = v18018;

    // 0x14184abbe: imul rcx, qword ptr [rbp - 0x18]
    rcx = t352;

    // 0x14184abd1: sub r8, rcx
    r8 = t353;

    // 0x14184abd9: add r8, rcx
    r8 = v18032;

    // 0x14184abf8: mov r14, qword ptr [rbp - 0x388]
    r14 = v10373;

    // 0x14184ac10: mov rax, qword ptr [rbp - 0x2a8]
    rax = v10515;

    // 0x14184ac25: mov rax, qword ptr [rbp - 0x2a0]
    rax = v10675;

    // 0x14184ac4c: mov rax, r14
    rax = v18183;

    // 0x14184ac4f: xor rax, r9
    rax = v18190;

    // 0x14184ac56: mov rcx, rax
    rcx = v18201;

    // 0x14184ac5d: mov rdi, rax
    rdi = v18201;

    // 0x14184ac74: mov r11, r14
    r11 = v18183;

    // 0x14184ac77: xor r11, r10
    r11 = v18237;

    // 0x14184ac7e: mov rcx, r11
    rcx = v18248;

    // 0x14184ac85: mov rax, r11
    rax = v18248;

    // 0x14184aca7: mov r10, r14
    r10 = v18183;

    // 0x14184acaa: xor r10, r9
    r10 = v18299;

    // 0x14184acb1: mov rcx, r10
    rcx = v18310;

    // 0x14184acb8: mov r11, r10
    r11 = v18310;

    // 0x14184ace6: or rdi, rcx
    rdi = v18341;

    // 0x14184acf3: xor r14, r9
    r14 = v18382;

    // 0x14184acfa: mov rcx, r14
    rcx = v18391;

    // 0x14184ad01: mov r10, r14
    r10 = v18391;

    // 0x14184ad22: or rax, rdi
    rax = v18375;

    // 0x14184ad28: mov rcx, qword ptr [rbp - 0x168]
    rcx = v5324;

    // 0x14184ad38: mov rdi, qword ptr [rbp - 0x3f8]
    rdi = v5490;

    // 0x14184ad49: mov r14, qword ptr [rbp - 0x3a0]
    r14 = v9479;

    // 0x14184ad97: mov rdi, r14
    rdi = v18575;

    // 0x14184ad9a: xor rdi, r10
    rdi = v18582;

    // 0x14184ada1: mov rcx, rdi
    rcx = v18593;

    // 0x14184ada8: mov r9, rdi
    r9 = v18593;

    // 0x14184adbf: mov rbx, r14
    rbx = v18575;

    // 0x14184adc2: xor rbx, r11
    rbx = v18629;

    // 0x14184adc9: mov rcx, rbx
    rcx = v18640;

    // 0x14184add0: mov rdi, rbx
    rdi = v18640;

    // 0x14184adf2: mov r11, r14
    r11 = v18575;

    // 0x14184adf5: xor r11, r10
    r11 = v18691;

    // 0x14184adfc: mov rcx, r11
    rcx = v18702;

    // 0x14184ae03: mov rbx, r11
    rbx = v18702;

    // 0x14184ae31: or r9, rcx
    r9 = v18733;

    // 0x14184ae3e: xor r14, r10
    r14 = v18774;

    // 0x14184ae45: mov rcx, r14
    rcx = v18783;

    // 0x14184ae4c: mov r11, r14
    r11 = v18783;

    // 0x14184ae6d: or rcx, r9
    rcx = v18767;

    // 0x14184ae73: mov rcx, qword ptr [rbp - 0x3e8]
    rcx = v7552;

    // 0x14184ae83: mov rdi, qword ptr [rbp - 0x3e0]
    rdi = v7718;

    // 0x14184ae94: mov r14, qword ptr [rbp - 0x3d8]
    r14 = v7786;

    // 0x14184aeac: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v7942;

    // 0x14184aebc: mov rcx, qword ptr [rbp - 0x2d8]
    rcx = v8098;

    // 0x14184aed9: mov rdi, r14
    rdi = v18963;

    // 0x14184aedc: xor rdi, r10
    rdi = v18970;

    // 0x14184aee3: mov rcx, rdi
    rcx = v18981;

    // 0x14184aeea: mov r9, rdi
    r9 = v18981;

    // 0x14184af01: mov r15, r14
    r15 = v18963;

    // 0x14184af04: xor r15, r11
    r15 = v19017;

    // 0x14184af0b: mov rcx, r15
    rcx = v19028;

    // 0x14184af12: mov rdi, r15
    rdi = v19028;

    // 0x14184af34: mov r11, r14
    r11 = v18963;

    // 0x14184af37: xor r11, r10
    r11 = v19079;

    // 0x14184af3e: mov rcx, r11
    rcx = v19090;

    // 0x14184af45: mov r15, r11
    r15 = v19090;

    // 0x14184af73: or r9, rcx
    r9 = v19121;

    // 0x14184af80: xor r14, r10
    r14 = v19162;

    // 0x14184af87: mov rcx, r14
    rcx = v19171;

    // 0x14184af8e: mov r11, r14
    r11 = v19171;

    // 0x14184afb3: or rcx, r9
    rcx = v19155;

    // 0x14184afba: mov rax, qword ptr [rbp - 0x418]
    rax = v5003;

    // 0x14184afca: mov rcx, qword ptr [rbp - 0x410]
    rcx = v5124;

    // 0x14184afe2: mov rax, qword ptr [rbp - 0x3b8]
    rax = v9127;

    // 0x14184b008: mov r11, rax
    r11 = v19343;

    // 0x14184b00b: xor r11, r10
    r11 = v19350;

    // 0x14184b012: mov rcx, r11
    rcx = v19361;

    // 0x14184b019: mov r9, r11
    r9 = v19361;

    // 0x14184b020: shr r9, cl
    r9 = v19376;

    // 0x14184b034: mov r11, rax
    r11 = v19343;

    // 0x14184b037: xor r11, r10
    r11 = v19401;

    // 0x14184b03e: mov rcx, r11
    rcx = v19412;

    // 0x14184b045: mov r15, r11
    r15 = v19412;

    // 0x14184b070: mov r15, rax
    r15 = v19343;

    // 0x14184b073: xor r15, r11
    r15 = v19468;

    // 0x14184b07a: mov rcx, r15
    rcx = v19479;

    // 0x14184b081: mov r13, r15
    r13 = v19479;

    // 0x14184b0ac: xor rax, r15
    rax = v19535;

    // 0x14184b0b3: mov rcx, rax
    rcx = v19544;

    // 0x14184b0ba: mov r13, rax
    r13 = v19544;

    // 0x14184b0c4: or r11, r10
    r11 = v19461;

    // 0x14184b0e5: or rcx, r11
    rcx = v19573;

    // 0x14184b0fb: mov rax, qword ptr [rbp - 0x2f8]
    rax = v4079;

    // 0x14184b134: mov r15, rax
    r15 = v19705;

    // 0x14184b137: xor r15, r11
    r15 = v19712;

    // 0x14184b13e: mov rcx, r15
    rcx = v19723;

    // 0x14184b145: mov r10, r15
    r10 = v19723;

    // 0x14184b160: mov r15, rax
    r15 = v19705;

    // 0x14184b163: xor r15, r11
    r15 = v19763;

    // 0x14184b16a: mov rcx, r15
    rcx = v19774;

    // 0x14184b171: mov r13, r15
    r13 = v19774;

    // 0x14184b19c: mov r9, rax
    r9 = v19705;

    // 0x14184b19f: xor r9, r15
    r9 = v19830;

    // 0x14184b1a6: mov rcx, r9
    rcx = v19841;

    // 0x14184b1ad: mov r13, r9
    r13 = v19841;

    // 0x14184b1d8: xor rax, r9
    rax = v19897;

    // 0x14184b1df: mov rcx, rax
    rcx = v19906;

    // 0x14184b1e6: mov r13, rax
    r13 = v19906;

    // 0x14184b1f0: or r15, r11
    r15 = v19823;

    // 0x14184b210: or rax, r15
    rax = v19935;

    // 0x14184b217: mov r9, qword ptr [rbp - 0x28]
    r9 = v2794;

    // 0x14184b223: mov rax, qword ptr [rbp - 0x3a8]
    rax = v11004;

    // 0x14184b233: mov rax, qword ptr [rbp - 0x2c0]
    rax = v11123;

    // 0x14184b243: mov rax, qword ptr [rbp - 0x2b8]
    rax = v11220;

    // 0x14184b260: mov r10, r9
    r10 = v20081;

    // 0x14184b263: xor r10, rax
    r10 = v20088;

    // 0x14184b26a: mov rcx, r10
    rcx = v20099;

    // 0x14184b271: mov r15, r10
    r15 = v20099;

    // 0x14184b28c: mov r11, r9
    r11 = v20081;

    // 0x14184b28f: xor r11, rax
    r11 = v20139;

    // 0x14184b296: mov rcx, r11
    rcx = v20150;

    // 0x14184b29d: mov r10, r11
    r10 = v20150;

    // 0x14184b2c8: mov r15, r9
    r15 = v20081;

    // 0x14184b2cb: xor r15, rax
    r15 = v20206;

    // 0x14184b2d2: mov rcx, r15
    rcx = v20217;

    // 0x14184b2d9: mov r13, r15
    r13 = v20217;

    // 0x14184b304: xor r9, rax
    r9 = v20273;

    // 0x14184b30b: mov rcx, r9
    rcx = v20282;

    // 0x14184b312: mov r13, r9
    r13 = v20282;

    // 0x14184b31c: or r15, r11
    r15 = v20199;

    // 0x14184b33d: or rax, r15
    rax = v20311;

    // 0x14184b343: mov rax, qword ptr [rbp - 0x188]
    rax = v4205;

    // 0x14184b34d: mov r9, qword ptr [rbp - 0x300]
    r9 = v3217;

    // 0x14184b35a: mov rax, qword ptr [rbp - 0x120]
    rax = v4349;

    // 0x14184b36a: mov rax, qword ptr [rbp - 0x118]
    rax = v4466;

    // 0x14184b387: mov rax, r9
    rax = v20439;

    // 0x14184b38a: xor rax, r15
    rax = v20446;

    // 0x14184b391: mov rcx, rax
    rcx = v20457;

    // 0x14184b398: mov r11, rax
    r11 = v20457;

    // 0x14184b3af: mov r13, r9
    r13 = v20439;

    // 0x14184b3b2: xor r13, rax
    r13 = v20493;

    // 0x14184b3b9: mov rcx, r13
    rcx = v20504;

    // 0x14184b3c0: mov r10, r13
    r10 = v20504;

    // 0x14184b3e2: mov r15, r9
    r15 = v20439;

    // 0x14184b3e5: xor r15, rax
    r15 = v20555;

    // 0x14184b3ec: mov rcx, r15
    rcx = v20566;

    // 0x14184b3f3: mov r13, r15
    r13 = v20566;

    // 0x14184b421: or r11, rcx
    r11 = v20597;

    // 0x14184b42e: xor r9, rax
    r9 = v20638;

    // 0x14184b435: mov rcx, r9
    rcx = v20647;

    // 0x14184b43c: mov r15, r9
    r15 = v20647;

    // 0x14184b463: or rax, r11
    rax = v20631;

    // 0x14184b46a: mov r14, qword ptr [rbp - 0x3d0]
    r14 = v10108;

    // 0x14184b47c: mov rax, qword ptr [rbp - 0x2d0]
    rax = v10219;

    // 0x14184b48c: mov rax, qword ptr [rbp - 0x2c8]
    rax = v10336;

    // 0x14184b4a9: mov rax, r14
    rax = v20789;

    // 0x14184b4ac: xor rax, r11
    rax = v20796;

    // 0x14184b4b3: mov rcx, rax
    rcx = v20807;

    // 0x14184b4ba: mov r10, rax
    r10 = v20807;

    // 0x14184b4d1: mov r15, r14
    r15 = v20789;

    // 0x14184b4d4: xor r15, rax
    r15 = v20843;

    // 0x14184b4db: mov rcx, r15
    rcx = v20854;

    // 0x14184b4e2: mov r9, r15
    r9 = v20854;

    // 0x14184b4e9: shr r9, cl
    r9 = v20869;

    // 0x14184b504: mov r11, r14
    r11 = v20789;

    // 0x14184b507: xor r11, rax
    r11 = v20905;

    // 0x14184b50e: mov rcx, r11
    rcx = v20916;

    // 0x14184b515: mov r15, r11
    r15 = v20916;

    // 0x14184b543: or r10, rcx
    r10 = v20947;

    // 0x14184b550: xor r14, rax
    r14 = v20988;

    // 0x14184b557: mov rcx, r14
    rcx = v20997;

    // 0x14184b55e: mov r11, r14
    r11 = v20997;

    // 0x14184b583: or rax, r10
    rax = v20981;

    // 0x14184b58a: mov rcx, qword ptr [rbp - 0x428]
    rcx = v7152;

    // 0x14184b594: mov rax, qword ptr [rbp - 0x208]
    rax = v2792;

    // 0x14184b5a6: mov rcx, qword ptr [rbp - 0x108]
    rcx = v7257;

    // 0x14184b5b5: mov rcx, qword ptr [rbp - 0x100]
    rcx = v7365;

    // 0x14184b5cf: mov r11, rax
    r11 = v21142;

    // 0x14184b5d2: xor r11, r10
    r11 = v21149;

    // 0x14184b5d9: mov rcx, r11
    rcx = v21160;

    // 0x14184b5e0: mov r13, r11
    r13 = v21160;

    // 0x14184b5fb: mov r15, rax
    r15 = v21142;

    // 0x14184b5fe: xor r15, r10
    r15 = v21200;

    // 0x14184b605: mov rcx, r15
    rcx = v21211;

    // 0x14184b60c: mov r11, r15
    r11 = v21211;

    // 0x14184b637: mov r10, rax
    r10 = v21142;

    // 0x14184b63a: xor r10, rdx
    r10 = v21267;

    // 0x14184b641: mov rcx, r10
    rcx = v21278;

    // 0x14184b648: mov r13, r10
    r13 = v21278;

    // 0x14184b673: xor rax, rdx
    rax = v21334;

    // 0x14184b67a: mov rcx, rax
    rcx = v21343;

    // 0x14184b681: mov r13, rax
    r13 = v21343;

    // 0x14184b68b: or r10, r15
    r10 = v21260;

    // 0x14184b6b1: or rax, r10
    rax = v21372;

    // 0x14184b6c6: mov rdi, qword ptr [rbp - 0x310]
    rdi = v3100;

    // 0x14184b6e9: mov ebx, 0x3fff
    rbx = 0x3fff;

    // 0x14184b709: mov rax, rdi
    rax = v21521;

    // 0x14184b70c: xor rax, r11
    rax = v21528;

    // 0x14184b713: mov rcx, rax
    rcx = v21539;

    // 0x14184b71a: mov r10, rax
    r10 = v21539;

    // 0x14184b731: mov rdx, rdi
    rdx = v21521;

    // 0x14184b734: xor rdx, rax
    rdx = v21575;

    // 0x14184b73b: mov rcx, rdx
    rcx = v21586;

    // 0x14184b742: mov r9, rdx
    r9 = v21586;

    // 0x14184b764: mov rdx, rdi
    rdx = v21521;

    // 0x14184b767: xor rdx, rax
    rdx = v21637;

    // 0x14184b76e: mov rcx, rdx
    rcx = v21648;

    // 0x14184b775: mov r11, rdx
    r11 = v21648;

    // 0x14184b7a3: or r10, rcx
    r10 = v21679;

    // 0x14184b7b0: xor rdi, rax
    rdi = v21720;

    // 0x14184b7b7: mov rcx, rdi
    rcx = v21729;

    // 0x14184b7be: mov rdx, rdi
    rdx = v21729;

    // 0x14184b7e1: or rax, r10
    rax = v21713;

    // 0x14184b7e8: mov rax, qword ptr [rbp - 0x408]
    rax = v8153;

    // 0x14184b7f2: mov r9, qword ptr [rbp - 0x320]
    r9 = v3066;

    // 0x14184b7fc: mov r14d, 0xff
    r14 = 0xff;

    // 0x14184b805: mov rax, qword ptr [rbp - 0xf0]
    rax = v8271;

    // 0x14184b81b: mov rax, qword ptr [rbp - 0x2f0]
    rax = v8428;

    // 0x14184b83d: mov r13, r9
    r13 = v21876;

    // 0x14184b840: xor r13, r15
    r13 = v21885;

    // 0x14184b847: mov rcx, r13
    rcx = v21896;

    // 0x14184b84e: mov r11, r13
    r11 = v21896;

    // 0x14184b862: mov rdx, r9
    rdx = v21876;

    // 0x14184b865: xor rdx, rax
    rdx = v21925;

    // 0x14184b86c: mov rcx, rdx
    rcx = v21936;

    // 0x14184b873: mov r10, rdx
    r10 = v21936;

    // 0x14184b8a5: mov r11, r9
    r11 = v21876;

    // 0x14184b8a8: xor r11, rdx
    r11 = v22003;

    // 0x14184b8af: mov rcx, r11
    rcx = v22014;

    // 0x14184b8b6: mov r15, r11
    r15 = v22014;

    // 0x14184b8d7: or r11, rax
    r11 = v21996;

    // 0x14184b8e4: xor r9, rax
    r9 = v22077;

    // 0x14184b8eb: mov rcx, r9
    rcx = v22086;

    // 0x14184b8f2: mov rdx, r9
    rdx = v22086;

    // 0x14184b919: or rax, r11
    rax = v22070;

    // 0x14184b92a: mov r9, qword ptr [rbp - 0x318]
    r9 = v4113;

    // 0x14184b965: mov rdx, r9
    rdx = v22243;

    // 0x14184b968: xor rdx, rax
    rdx = v22250;

    // 0x14184b96f: mov rcx, rdx
    rcx = v22261;

    // 0x14184b976: mov r13, rdx
    r13 = v22261;

    // 0x14184b994: mov rdx, r9
    rdx = v22243;

    // 0x14184b997: xor rdx, rax
    rdx = v22308;

    // 0x14184b99e: mov rcx, rdx
    rcx = v22319;

    // 0x14184b9a5: mov r11, rdx
    r11 = v22319;

    // 0x14184b9d0: mov rdx, r9
    rdx = v22243;

    // 0x14184b9d3: xor rdx, rax
    rdx = v22375;

    // 0x14184b9da: mov rcx, rdx
    rcx = v22386;

    // 0x14184b9e1: mov rdi, rdx
    rdi = v22386;

    // 0x14184b9e8: shr rdi, cl
    rdi = v22401;

    // 0x14184ba0c: xor r9, rdx
    r9 = v22442;

    // 0x14184ba13: mov rcx, r9
    rcx = v22451;

    // 0x14184ba1a: mov rax, r9
    rax = v22451;

    // 0x14184ba24: or r13, r15
    r13 = v22368;

    // 0x14184ba41: or rcx, r13
    rcx = v22480;

    // 0x14184ba52: mov r9, qword ptr [rbp - 0x328]
    r9 = v3143;

    // 0x14184ba8d: mov rdx, r9
    rdx = v22608;

    // 0x14184ba90: xor rdx, rax
    rdx = v22615;

    // 0x14184ba97: mov rcx, rdx
    rcx = v22626;

    // 0x14184ba9e: mov r13, rdx
    r13 = v22626;

    // 0x14184babc: mov rdx, r9
    rdx = v22608;

    // 0x14184babf: xor rdx, rax
    rdx = v22673;

    // 0x14184bac6: mov rcx, rdx
    rcx = v22684;

    // 0x14184bacd: mov r10, rdx
    r10 = v22684;

    // 0x14184baf8: mov r13, r9
    r13 = v22608;

    // 0x14184bafb: xor r13, rax
    r13 = v22740;

    // 0x14184bb02: mov rcx, r13
    rcx = v22751;

    // 0x14184bb09: mov rdx, r13
    rdx = v22751;

    // 0x14184bb34: xor r9, rax
    r9 = v22807;

    // 0x14184bb3b: mov rcx, r9
    rcx = v22816;

    // 0x14184bb42: mov rdx, r9
    rdx = v22816;

    // 0x14184bb4c: or r13, r15
    r13 = v22733;

    // 0x14184bb69: or rax, r13
    rax = v22845;

    // 0x14184bb77: mov rax, qword ptr [rbp - 0x400]
    rax = v10728;

    // 0x14184bb81: mov r12, qword ptr [rbp - 0x460]
    r12 = v3285;

    // 0x14184bb8e: mov rax, qword ptr [rbp - 0x2e8]
    rax = v10847;

    // 0x14184bb98: mov edi, 0x7ff
    rdi = 0x7ff;

    // 0x14184bba3: mov rax, qword ptr [rbp - 0x2e0]
    rax = v10944;

    // 0x14184bbc0: mov rax, r12
    rax = v22982;

    // 0x14184bbc3: xor rax, r15
    rax = v22989;

    // 0x14184bbca: mov rcx, rax
    rcx = v23000;

    // 0x14184bbd1: mov r11, rax
    r11 = v23000;

    // 0x14184bbe8: mov rdx, r12
    rdx = v22982;

    // 0x14184bbeb: xor rdx, rax
    rdx = v23036;

    // 0x14184bbf2: mov rcx, rdx
    rcx = v23047;

    // 0x14184bbf9: mov r10, rdx
    r10 = v23047;

    // 0x14184bc1b: mov rdx, r12
    rdx = v22982;

    // 0x14184bc1e: xor rdx, rax
    rdx = v23098;

    // 0x14184bc25: mov rcx, rdx
    rcx = v23109;

    // 0x14184bc2c: mov r15, rdx
    r15 = v23109;

    // 0x14184bc5a: or r11, rcx
    r11 = v23140;

    // 0x14184bc67: xor r12, rax
    r12 = v23181;

    // 0x14184bc6e: mov rcx, r12
    rcx = v23190;

    // 0x14184bc75: mov rdx, r12
    rdx = v23190;

    // 0x14184bc99: or rax, r11
    rax = v23174;

    // 0x14184bca0: mov rax, qword ptr [rbp - 0x450]
    rax = v4523;

    // 0x14184bcaa: mov r11, qword ptr [rbp - 0x330]
    r11 = v3425;

    // 0x14184bcb7: mov rax, qword ptr [rbp - 0x138]
    rax = v4656;

    // 0x14184bcc4: mov r12d, 0x7ff
    r12 = 0x7ff;

    // 0x14184bccd: mov rax, qword ptr [rbp - 0x130]
    rax = v4796;

    // 0x14184bcdd: and r11d, esi
    r11 = 0x0;

    // 0x14184bcea: mov rdx, r11
    rdx = v23335;

    // 0x14184bced: xor rdx, rax
    rdx = v23342;

    // 0x14184bcf4: mov rcx, rdx
    rcx = v23353;

    // 0x14184bcfb: mov r15, rdx
    r15 = v23353;

    // 0x14184bd09: or r10d, r9d
    r10 = 0x3e00;

    // 0x14184bd13: movabs rax, 0xda25dd35aa7312ef
    rax = 0xda25dd35aa7312ef;

    // 0x14184bd1d: mov rdx, r11
    rdx = v23335;

    // 0x14184bd20: xor rdx, rax
    rdx = v23407;

    // 0x14184bd27: mov rcx, rdx
    rcx = v23418;

    // 0x14184bd2a: shr rcx, 0x3c
    rcx = 0x3;

    // 0x14184bd2e: mov r9, rdx
    r9 = v23418;

    // 0x14184bd3b: imul r9, rax
    r9 = 0xf2dcaf81862b7bb5;

    // 0x14184bd3f: xor r15, r9
    r15 = 0xb8322f7ac6808b1f;

    // 0x14184bd42: movabs rsi, 0xdba5b4ea26db29d7
    rsi = 0xdba5b4ea26db29d7;

    // 0x14184bd4c: mov rdx, r11
    rdx = v23335;

    // 0x14184bd4f: xor rdx, rsi
    rdx = v23465;

    // 0x14184bd52: imul rdx, rsi
    rdx = 0xa8aa11870b09291;

    // 0x14040299d: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x29;
    *(uint64_t*)0x7fff001fee38 = 0x1404029a2;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t354;
    *(uint8_t*)0x7fff001fee4e = t355;
    *(uint8_t*)0x7fff001fee4d = t356;
    *(uint8_t*)0x7fff001fee4c = t357;
    *(uint8_t*)0x7fff001fee4b = t358;
    *(uint8_t*)0x7fff001fee4a = t359;
    *(uint8_t*)0x7fff001fee49 = t360;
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
    *(uint8_t*)0x7fff001fee77 = t361;
    *(uint8_t*)0x7fff001fee76 = t362;
    *(uint8_t*)0x7fff001fee75 = t363;
    *(uint8_t*)0x7fff001fee74 = t364;
    *(uint8_t*)0x7fff001fee73 = t365;
    *(uint8_t*)0x7fff001fee72 = t366;
    *(uint8_t*)0x7fff001fee71 = t367;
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
    *(uint8_t*)0x7fff001fee97 = t368;
    *(uint8_t*)0x7fff001fee96 = t369;
    *(uint8_t*)0x7fff001fee95 = t370;
    *(uint8_t*)0x7fff001fee94 = t371;
    *(uint8_t*)0x7fff001fee93 = t372;
    *(uint8_t*)0x7fff001fee92 = t373;
    *(uint8_t*)0x7fff001fee91 = t374;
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
    *(uint8_t*)0x7fff001feecf = t375;
    *(uint8_t*)0x7fff001feece = t376;
    *(uint8_t*)0x7fff001feecd = t377;
    *(uint8_t*)0x7fff001feecc = t378;
    *(uint8_t*)0x7fff001feecb = t379;
    *(uint8_t*)0x7fff001feeca = t380;
    *(uint8_t*)0x7fff001feec9 = t381;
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
    *(uint8_t*)0x7fff001fee27 = t382;
    *(uint8_t*)0x7fff001fee26 = t383;
    *(uint8_t*)0x7fff001fee25 = t384;
    *(uint8_t*)0x7fff001fee24 = t385;
    *(uint8_t*)0x7fff001fee23 = t386;
    *(uint8_t*)0x7fff001fee22 = t387;
    *(uint8_t*)0x7fff001fee21 = t388;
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
    *(uint8_t*)0x7fff001fef2f = t389;
    *(uint8_t*)0x7fff001fef2e = t390;
    *(uint8_t*)0x7fff001fef2d = t391;
    *(uint8_t*)0x7fff001fef2c = t392;
    *(uint8_t*)0x7fff001fef2b = t393;
    *(uint8_t*)0x7fff001fef2a = t394;
    *(uint8_t*)0x7fff001fef29 = t395;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t396;
    *(uint8_t*)0x7fff001fef3e = t397;
    *(uint8_t*)0x7fff001fef3d = t398;
    *(uint8_t*)0x7fff001fef3c = t399;
    *(uint8_t*)0x7fff001fef3b = t400;
    *(uint8_t*)0x7fff001fef3a = t401;
    *(uint8_t*)0x7fff001fef39 = t402;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t403;
    *(uint8_t*)0x7fff001fef46 = t404;
    *(uint8_t*)0x7fff001fef45 = t405;
    *(uint8_t*)0x7fff001fef44 = t406;
    *(uint8_t*)0x7fff001fef43 = t407;
    *(uint8_t*)0x7fff001fef42 = t408;
    *(uint8_t*)0x7fff001fef41 = t409;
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
    *(uint8_t*)0x7fff001fef67 = t410;
    *(uint8_t*)0x7fff001fef66 = t411;
    *(uint8_t*)0x7fff001fef65 = t412;
    *(uint8_t*)0x7fff001fef64 = t413;
    *(uint8_t*)0x7fff001fef63 = t414;
    *(uint8_t*)0x7fff001fef62 = t415;
    *(uint8_t*)0x7fff001fef61 = t416;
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
    *(uint8_t*)0x7fff001fef97 = t417;
    *(uint8_t*)0x7fff001fef96 = t418;
    *(uint8_t*)0x7fff001fef95 = t419;
    *(uint8_t*)0x7fff001fef94 = t420;
    *(uint8_t*)0x7fff001fef93 = t421;
    *(uint8_t*)0x7fff001fef92 = t422;
    *(uint8_t*)0x7fff001fef91 = t423;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t424;
    *(uint8_t*)0x7fff001fef9e = t425;
    *(uint8_t*)0x7fff001fef9d = t426;
    *(uint8_t*)0x7fff001fef9c = t427;
    *(uint8_t*)0x7fff001fef9b = t428;
    *(uint8_t*)0x7fff001fef9a = t429;
    *(uint8_t*)0x7fff001fef99 = t430;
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
    *(uint8_t*)0x7fff001fefb7 = t431;
    *(uint8_t*)0x7fff001fefb6 = t432;
    *(uint8_t*)0x7fff001fefb5 = t433;
    *(uint8_t*)0x7fff001fefb4 = t434;
    *(uint8_t*)0x7fff001fefb3 = t435;
    *(uint8_t*)0x7fff001fefb2 = t436;
    *(uint8_t*)0x7fff001fefb1 = t437;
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

    // 0x1404029ac: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141bc2aa4: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0xaf;
    *(uint8_t*)0x7fff001fee46 = 0x3;
    *(uint8_t*)0x7fff001fee45 = 0x55;
    *(uint8_t*)0x7fff001fee44 = 0x28;
    *(uint8_t*)0x7fff001fee43 = 0x5c;
    *(uint8_t*)0x7fff001fee42 = 0xfa;
    *(uint8_t*)0x7fff001fee41 = 0xfc;
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141bc2ab5: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x85;
    *(uint8_t*)0x7fff001fefde = 0xd6;
    *(uint8_t*)0x7fff001fefdd = 0xaa;
    *(uint8_t*)0x7fff001fefdc = 0x9c;
    *(uint8_t*)0x7fff001fefdb = 0xa3;
    *(uint8_t*)0x7fff001fefda = 0x4;
    *(uint8_t*)0x7fff001fefd9 = 0x6b;
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141847f0a: push rbp
    *(uint8_t*)0x7fff001fee37 = t410;
    *(uint8_t*)0x7fff001fee36 = t411;
    *(uint8_t*)0x7fff001fee35 = t412;
    *(uint8_t*)0x7fff001fee34 = t413;
    *(uint8_t*)0x7fff001fee33 = t414;
    *(uint8_t*)0x7fff001fee32 = t415;
    *(uint8_t*)0x7fff001fee31 = t416;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141847f48: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xec04fb364f3d50b0;

    // 0x141847f61: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v2834;

    // 0x141847f79: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v2828;

    // 0x141847f80: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2832;

    // 0x141847fb1: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v2956;

    // 0x141847fbf: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x85;
    *(uint8_t*)0x7fff001fedd6 = 0xd6;
    *(uint8_t*)0x7fff001fedd5 = 0xaa;
    *(uint8_t*)0x7fff001fedd4 = 0x9c;
    *(uint8_t*)0x7fff001fedd3 = 0xa3;
    *(uint8_t*)0x7fff001fedd2 = 0x4;
    *(uint8_t*)0x7fff001fedd1 = 0x6b;
    *(uint64_t*)0x7fff001fedd0 = v2798;

    // 0x141847fc6: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v2988;

    // 0x141847fea: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3025;

    // 0x141847ff5: mov qword ptr [rbp - 0x308], rcx
    *(uint8_t*)0x7fff001feb2f = 0x0;
    *(uint8_t*)0x7fff001feb2e = 0x0;
    *(uint8_t*)0x7fff001feb2d = 0x0;
    *(uint8_t*)0x7fff001feb2c = 0x0;
    *(uint8_t*)0x7fff001feb2b = 0x0;
    *(uint8_t*)0x7fff001feb2a = 0x0;
    *(uint8_t*)0x7fff001feb29 = 0x0;
    *(uint64_t*)0x7fff001feb28 = v3046;

    // 0x141848003: mov qword ptr [rbp - 0x320], rdx
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x0;
    *(uint8_t*)0x7fff001feb14 = 0x0;
    *(uint8_t*)0x7fff001feb13 = 0x0;
    *(uint8_t*)0x7fff001feb12 = 0x0;
    *(uint8_t*)0x7fff001feb11 = 0x0;
    *(uint64_t*)0x7fff001feb10 = v3066;

    // 0x141848016: mov qword ptr [rbp - 0x310], rcx
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x0;
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0x0;
    *(uint8_t*)0x7fff001feb21 = 0x0;
    *(uint64_t*)0x7fff001feb20 = v3100;

    // 0x141848030: mov qword ptr [rbp - 0x328], rcx
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x0;
    *(uint8_t*)0x7fff001feb0c = 0x0;
    *(uint8_t*)0x7fff001feb0b = 0x0;
    *(uint8_t*)0x7fff001feb0a = 0x0;
    *(uint8_t*)0x7fff001feb09 = 0x0;
    *(uint64_t*)0x7fff001feb08 = v3143;

    // 0x141848059: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2794;

    // 0x141848061: mov qword ptr [rbp - 0x300], rdx
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x0;
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x0;
    *(uint8_t*)0x7fff001feb31 = 0x0;
    *(uint64_t*)0x7fff001feb30 = v3217;

    // 0x1418480a6: mov qword ptr [rbp - 0x460], rdx
    *(uint8_t*)0x7fff001fe9d7 = 0x0;
    *(uint8_t*)0x7fff001fe9d6 = 0x0;
    *(uint8_t*)0x7fff001fe9d5 = 0x0;
    *(uint8_t*)0x7fff001fe9d4 = 0x0;
    *(uint8_t*)0x7fff001fe9d3 = 0x0;
    *(uint8_t*)0x7fff001fe9d2 = 0x0;
    *(uint8_t*)0x7fff001fe9d1 = 0x0;
    *(uint64_t*)0x7fff001fe9d0 = v3285;

    // 0x141848113: mov qword ptr [rbp - 0x330], rcx
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x0;
    *(uint8_t*)0x7fff001feb01 = 0x0;
    *(uint64_t*)0x7fff001feb00 = v3425;

    // 0x141848125: mov qword ptr [rbp - 0x4e0], rdi
    *(uint8_t*)0x7fff001fe957 = 0x0;
    *(uint8_t*)0x7fff001fe956 = 0x0;
    *(uint8_t*)0x7fff001fe955 = 0x0;
    *(uint8_t*)0x7fff001fe954 = 0x0;
    *(uint8_t*)0x7fff001fe953 = 0x0;
    *(uint8_t*)0x7fff001fe952 = 0x0;
    *(uint8_t*)0x7fff001fe951 = 0x0;
    *(uint64_t*)0x7fff001fe950 = v3447;

    // 0x14184813e: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141848145: mov qword ptr [rbp - 0x1e8], r8
    *(uint64_t*)0x7fff001fec48 = v3496;

    // 0x141848153: mov dword ptr [rbp - 0x160], edi
    *(uint32_t*)0x7fff001fecd0 = 0x1;

    // 0x141848163: mov qword ptr [rbp - 0x128], rax
    *(uint64_t*)0x7fff001fed08 = v3314;

    // 0x14184818f: mov qword ptr [rbp - 0x110], r14
    *(uint64_t*)0x7fff001fed20 = v3419;

    // 0x1418481a5: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418481ac: mov qword ptr [rbp - 0x1e0], r8
    *(uint64_t*)0x7fff001fec50 = v3624;

    // 0x1418481b9: mov dword ptr [rbp - 0x1d8], edx
    *(uint32_t*)0x7fff001fec58 = 0x1;

    // 0x1418481fa: mov qword ptr [rbp - 0x340], rcx
    *(uint8_t*)0x7fff001feaf7 = 0xaf;
    *(uint8_t*)0x7fff001feaf6 = 0x3;
    *(uint8_t*)0x7fff001feaf5 = 0x55;
    *(uint8_t*)0x7fff001feaf4 = 0x28;
    *(uint8_t*)0x7fff001feaf3 = 0x5c;
    *(uint8_t*)0x7fff001feaf2 = 0xfa;
    *(uint8_t*)0x7fff001feaf1 = 0xfc;
    *(uint64_t*)0x7fff001feaf0 = v3692;

    // 0x141848206: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t438;
    *(uint8_t*)0x7fff001fecf6 = t439;
    *(uint8_t*)0x7fff001fecf5 = t440;
    *(uint8_t*)0x7fff001fecf4 = t441;
    *(uint8_t*)0x7fff001fecf3 = t442;
    *(uint8_t*)0x7fff001fecf2 = t443;
    *(uint8_t*)0x7fff001fecf1 = t444;
    *(uint64_t*)0x7fff001fecf0 = v3705;

    // 0x141848212: mov qword ptr [rbp - 0x1f0], rcx
    *(uint8_t*)0x7fff001fec47 = t445;
    *(uint8_t*)0x7fff001fec46 = t446;
    *(uint8_t*)0x7fff001fec45 = t447;
    *(uint8_t*)0x7fff001fec44 = t448;
    *(uint8_t*)0x7fff001fec43 = t449;
    *(uint8_t*)0x7fff001fec42 = t450;
    *(uint8_t*)0x7fff001fec41 = t451;
    *(uint64_t*)0x7fff001fec40 = v3718;

    // 0x14184821e: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3731;

    // 0x141848227: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3744;

    // 0x141848230: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v3757;

    // 0x14184823c: mov qword ptr [rbp - 0x2b0], rcx
    *(uint8_t*)0x7fff001feb87 = t452;
    *(uint8_t*)0x7fff001feb86 = t453;
    *(uint8_t*)0x7fff001feb85 = t454;
    *(uint8_t*)0x7fff001feb84 = t455;
    *(uint8_t*)0x7fff001feb83 = t456;
    *(uint8_t*)0x7fff001feb82 = t457;
    *(uint8_t*)0x7fff001feb81 = t458;
    *(uint64_t*)0x7fff001feb80 = v3770;

    // 0x14184824b: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t459;
    *(uint8_t*)0x7fff001fecb6 = t460;
    *(uint8_t*)0x7fff001fecb5 = t461;
    *(uint8_t*)0x7fff001fecb4 = t462;
    *(uint8_t*)0x7fff001fecb3 = t463;
    *(uint8_t*)0x7fff001fecb2 = t464;
    *(uint8_t*)0x7fff001fecb1 = t465;
    *(uint64_t*)0x7fff001fecb0 = v3783;

    // 0x14184825a: mov qword ptr [rbp - 0x348], rcx
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x1;
    *(uint8_t*)0x7fff001feaeb = 0x40;
    *(uint8_t*)0x7fff001feaea = 0x0;
    *(uint8_t*)0x7fff001feae9 = 0x3d;
    *(uint64_t*)0x7fff001feae8 = v3796;

    // 0x141848269: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = t466;
    *(uint8_t*)0x7fff001fec6e = t467;
    *(uint8_t*)0x7fff001fec6d = t468;
    *(uint8_t*)0x7fff001fec6c = t469;
    *(uint8_t*)0x7fff001fec6b = t470;
    *(uint8_t*)0x7fff001fec6a = t471;
    *(uint8_t*)0x7fff001fec69 = t472;
    *(uint64_t*)0x7fff001fec68 = v3809;

    // 0x141848278: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3822;

    // 0x141848287: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t473;
    *(uint8_t*)0x7fff001fed66 = t474;
    *(uint8_t*)0x7fff001fed65 = t475;
    *(uint8_t*)0x7fff001fed64 = t476;
    *(uint8_t*)0x7fff001fed63 = t477;
    *(uint8_t*)0x7fff001fed62 = t478;
    *(uint8_t*)0x7fff001fed61 = t479;
    *(uint64_t*)0x7fff001fed60 = v3835;

    // 0x141848296: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = t480;
    *(uint8_t*)0x7fff001fec66 = t481;
    *(uint8_t*)0x7fff001fec65 = t482;
    *(uint8_t*)0x7fff001fec64 = t483;
    *(uint8_t*)0x7fff001fec63 = t484;
    *(uint8_t*)0x7fff001fec62 = t485;
    *(uint8_t*)0x7fff001fec61 = t486;
    *(uint64_t*)0x7fff001fec60 = v3848;

    // 0x1418482a5: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t487;
    *(uint8_t*)0x7fff001fedae = t488;
    *(uint8_t*)0x7fff001fedad = t489;
    *(uint8_t*)0x7fff001fedac = t490;
    *(uint8_t*)0x7fff001fedab = t491;
    *(uint8_t*)0x7fff001fedaa = t492;
    *(uint8_t*)0x7fff001feda9 = t493;
    *(uint64_t*)0x7fff001feda8 = v3861;

    // 0x1418482b4: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t494;
    *(uint8_t*)0x7fff001fed4e = t495;
    *(uint8_t*)0x7fff001fed4d = t496;
    *(uint8_t*)0x7fff001fed4c = t497;
    *(uint8_t*)0x7fff001fed4b = t498;
    *(uint8_t*)0x7fff001fed4a = t499;
    *(uint8_t*)0x7fff001fed49 = t500;
    *(uint64_t*)0x7fff001fed48 = v3874;

    // 0x1418482c3: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t501;
    *(uint8_t*)0x7fff001fed3e = t502;
    *(uint8_t*)0x7fff001fed3d = t503;
    *(uint8_t*)0x7fff001fed3c = t504;
    *(uint8_t*)0x7fff001fed3b = t505;
    *(uint8_t*)0x7fff001fed3a = t506;
    *(uint8_t*)0x7fff001fed39 = t507;
    *(uint64_t*)0x7fff001fed38 = v3887;

    // 0x1418482d2: mov qword ptr [rbp - 0x4d0], rcx
    *(uint8_t*)0x7fff001fe967 = 0x0;
    *(uint8_t*)0x7fff001fe966 = 0x0;
    *(uint8_t*)0x7fff001fe965 = 0x0;
    *(uint8_t*)0x7fff001fe964 = 0x0;
    *(uint8_t*)0x7fff001fe963 = 0x0;
    *(uint8_t*)0x7fff001fe962 = 0x0;
    *(uint8_t*)0x7fff001fe961 = 0x0;
    *(uint64_t*)0x7fff001fe960 = v3900;

    // 0x1418482e1: mov qword ptr [rbp - 0x4c8], rcx
    *(uint8_t*)0x7fff001fe96f = 0x0;
    *(uint8_t*)0x7fff001fe96e = 0x0;
    *(uint8_t*)0x7fff001fe96d = 0x0;
    *(uint8_t*)0x7fff001fe96c = 0x0;
    *(uint8_t*)0x7fff001fe96b = 0x0;
    *(uint8_t*)0x7fff001fe96a = 0x0;
    *(uint8_t*)0x7fff001fe969 = 0x0;
    *(uint64_t*)0x7fff001fe968 = v3913;

    // 0x1418482f0: mov qword ptr [rbp - 0x4d8], rcx
    *(uint8_t*)0x7fff001fe95f = t508;
    *(uint8_t*)0x7fff001fe95e = t509;
    *(uint8_t*)0x7fff001fe95d = t510;
    *(uint8_t*)0x7fff001fe95c = t511;
    *(uint8_t*)0x7fff001fe95b = t512;
    *(uint8_t*)0x7fff001fe95a = t513;
    *(uint8_t*)0x7fff001fe959 = t514;
    *(uint64_t*)0x7fff001fe958 = v3926;

    // 0x1418482ff: mov qword ptr [rbp - 0x4f0], rcx
    *(uint8_t*)0x7fff001fe947 = 0x0;
    *(uint8_t*)0x7fff001fe946 = 0x0;
    *(uint8_t*)0x7fff001fe945 = 0x0;
    *(uint8_t*)0x7fff001fe944 = 0x0;
    *(uint8_t*)0x7fff001fe943 = 0x0;
    *(uint8_t*)0x7fff001fe942 = 0x0;
    *(uint8_t*)0x7fff001fe941 = 0x0;
    *(uint64_t*)0x7fff001fe940 = v3939;

    // 0x14184830e: mov qword ptr [rbp - 0x4e8], rcx
    *(uint8_t*)0x7fff001fe94f = 0x0;
    *(uint8_t*)0x7fff001fe94e = 0x0;
    *(uint8_t*)0x7fff001fe94d = 0x0;
    *(uint8_t*)0x7fff001fe94c = 0x0;
    *(uint8_t*)0x7fff001fe94b = 0x0;
    *(uint8_t*)0x7fff001fe94a = 0x0;
    *(uint8_t*)0x7fff001fe949 = 0x0;
    *(uint64_t*)0x7fff001fe948 = v3952;

    // 0x141848347: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14184834e: mov qword ptr [rbp - 0x150], r8
    *(uint64_t*)0x7fff001fece0 = v4022;

    // 0x14184835b: mov dword ptr [rbp - 0x158], ecx
    *(uint32_t*)0x7fff001fecd8 = 0x1;

    // 0x141848361: mov qword ptr [rbp - 0x208], rbx
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v2792;

    // 0x14184836f: mov qword ptr [rbp - 0x338], rax
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x0;
    *(uint8_t*)0x7fff001feafc = 0x0;
    *(uint8_t*)0x7fff001feafb = 0x0;
    *(uint8_t*)0x7fff001feafa = 0x0;
    *(uint8_t*)0x7fff001feaf9 = 0x0;
    *(uint64_t*)0x7fff001feaf8 = v4059;

    // 0x14184837d: mov qword ptr [rbp - 0x2f8], rcx
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint64_t*)0x7fff001feb38 = v4079;

    // 0x14184838f: mov qword ptr [rbp - 0x318], rbx
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x0;
    *(uint8_t*)0x7fff001feb1c = 0x0;
    *(uint8_t*)0x7fff001feb1b = 0x0;
    *(uint8_t*)0x7fff001feb1a = 0x0;
    *(uint8_t*)0x7fff001feb19 = 0x0;
    *(uint64_t*)0x7fff001feb18 = v4113;

    // 0x1418483c3: mov qword ptr [rbp - 0x188], rdi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint64_t*)0x7fff001feca8 = v4205;

    // 0x1418483fa: mov qword ptr [rbp - 0x4b0], r11
    *(uint8_t*)0x7fff001fe987 = 0x0;
    *(uint8_t*)0x7fff001fe986 = 0x0;
    *(uint8_t*)0x7fff001fe985 = 0x0;
    *(uint8_t*)0x7fff001fe984 = 0x0;
    *(uint8_t*)0x7fff001fe983 = 0x0;
    *(uint8_t*)0x7fff001fe982 = 0x0;
    *(uint8_t*)0x7fff001fe981 = 0x0;
    *(uint64_t*)0x7fff001fe980 = v4269;

    // 0x14184841d: cmp r8b, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14184842e: mov qword ptr [rbp - 0x120], r11
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4349;

    // 0x141848461: cmp r10b, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141848468: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14184847d: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4466;

    // 0x1418484b1: mov qword ptr [rbp - 0x450], rdi
    *(uint8_t*)0x7fff001fe9e7 = 0x0;
    *(uint8_t*)0x7fff001fe9e6 = 0x0;
    *(uint8_t*)0x7fff001fe9e5 = 0x0;
    *(uint8_t*)0x7fff001fe9e4 = 0x0;
    *(uint8_t*)0x7fff001fe9e3 = 0x0;
    *(uint8_t*)0x7fff001fe9e2 = 0x0;
    *(uint8_t*)0x7fff001fe9e1 = 0x0;
    *(uint64_t*)0x7fff001fe9e0 = v4523;

    // 0x1418484e3: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418484f0: mov byte ptr [rbp - 9], bl
    *(uint8_t*)0x7fff001fee27 = 0x0;

    // 0x1418484f3: cmp r9b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141848509: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4656;

    // 0x14184852e: cmp r8b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141848535: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141848543: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14184855e: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4796;

    // 0x1418485ba: mov dword ptr [rbp - 0x170], ebx
    *(uint32_t*)0x7fff001fecc0 = 0x0;

    // 0x1418485c6: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v4887;

    // 0x1418485d1: mov qword ptr [rbp - 0x90], r15
    *(uint64_t*)0x7fff001feda0 = v4186;

    // 0x1418485e9: cmp r8b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418485f9: mov qword ptr [rbp - 0x418], r8
    *(uint8_t*)0x7fff001fea1f = 0x0;
    *(uint8_t*)0x7fff001fea1e = 0x0;
    *(uint8_t*)0x7fff001fea1d = 0x0;
    *(uint8_t*)0x7fff001fea1c = 0x0;
    *(uint8_t*)0x7fff001fea1b = 0x0;
    *(uint8_t*)0x7fff001fea1a = 0x0;
    *(uint8_t*)0x7fff001fea19 = 0x0;
    *(uint64_t*)0x7fff001fea18 = v5003;

    // 0x141848628: cmp r9b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141848640: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141848655: mov qword ptr [rbp - 0x410], rax
    *(uint8_t*)0x7fff001fea27 = 0x0;
    *(uint8_t*)0x7fff001fea26 = 0x0;
    *(uint8_t*)0x7fff001fea25 = 0x0;
    *(uint8_t*)0x7fff001fea24 = 0x0;
    *(uint8_t*)0x7fff001fea23 = 0x0;
    *(uint8_t*)0x7fff001fea22 = 0x0;
    *(uint8_t*)0x7fff001fea21 = 0x0;
    *(uint64_t*)0x7fff001fea20 = v5124;

    // 0x1418486b5: mov dword ptr [rbp - 0x20], ebx
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x1418486bb: test dil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418486c5: mov qword ptr [rbp - 0x178], r9
    *(uint64_t*)0x7fff001fecb8 = v5270;

    // 0x1418486cc: cmp dil, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418486e3: mov qword ptr [rbp - 0x168], rdi
    *(uint64_t*)0x7fff001fecc8 = v5324;

    // 0x141848715: cmp al, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14184871c: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14184872a: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141848743: mov qword ptr [rbp - 0x3f8], rax
    *(uint8_t*)0x7fff001fea3f = 0x0;
    *(uint8_t*)0x7fff001fea3e = 0x0;
    *(uint8_t*)0x7fff001fea3d = 0x0;
    *(uint8_t*)0x7fff001fea3c = 0x0;
    *(uint8_t*)0x7fff001fea3b = 0x0;
    *(uint8_t*)0x7fff001fea3a = 0x0;
    *(uint8_t*)0x7fff001fea39 = 0x0;
    *(uint64_t*)0x7fff001fea38 = v5490;

    // 0x1418487ca: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418487d1: mov qword ptr [rbp - 0x148], rsi
    *(uint64_t*)0x7fff001fece8 = v5661;

    // 0x1418487ea: mov qword ptr [rbp - 0x1c0], r9
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v5530;

    // 0x14184881d: mov qword ptr [rbp - 0x1f8], rdx
    *(uint64_t*)0x7fff001fec38 = v5575;

    // 0x141848832: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141848839: mov qword ptr [rbp - 0x3c8], rsi
    *(uint8_t*)0x7fff001fea6f = 0x0;
    *(uint8_t*)0x7fff001fea6e = 0x0;
    *(uint8_t*)0x7fff001fea6d = 0x0;
    *(uint8_t*)0x7fff001fea6c = 0x0;
    *(uint8_t*)0x7fff001fea6b = 0x0;
    *(uint8_t*)0x7fff001fea6a = 0x0;
    *(uint8_t*)0x7fff001fea69 = 0x0;
    *(uint64_t*)0x7fff001fea68 = v5798;

    // 0x141848845: mov dword ptr [rbp - 0x24c], ecx
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x1;
    *(uint32_t*)0x7fff001febe4 = 0x1;

    // 0x141848886: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14184888c: mov qword ptr [rbp - 0x3c0], rcx
    *(uint8_t*)0x7fff001fea77 = 0x0;
    *(uint8_t*)0x7fff001fea76 = 0x0;
    *(uint8_t*)0x7fff001fea75 = 0x0;
    *(uint8_t*)0x7fff001fea74 = 0x0;
    *(uint8_t*)0x7fff001fea73 = 0x0;
    *(uint8_t*)0x7fff001fea72 = 0x0;
    *(uint8_t*)0x7fff001fea71 = 0x0;
    *(uint64_t*)0x7fff001fea70 = v5897;

    // 0x14184889b: mov dword ptr [rbp - 0x248], eax
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint8_t*)0x7fff001febe8 = 0x1;
    *(uint32_t*)0x7fff001febe8 = 0x1;

    // 0x1418488c1: mov dword ptr [rbp - 0x26c], eax
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint32_t*)0x7fff001febc4 = 0x0;

    // 0x1418488dc: test r13b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418488e7: cmp cl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418488f8: mov qword ptr [rbp - 0x438], r9
    *(uint8_t*)0x7fff001fe9ff = 0x0;
    *(uint8_t*)0x7fff001fe9fe = 0x0;
    *(uint8_t*)0x7fff001fe9fd = 0x0;
    *(uint8_t*)0x7fff001fe9fc = 0x0;
    *(uint8_t*)0x7fff001fe9fb = 0x0;
    *(uint8_t*)0x7fff001fe9fa = 0x0;
    *(uint8_t*)0x7fff001fe9f9 = 0x0;
    *(uint64_t*)0x7fff001fe9f8 = v6052;

    // 0x14184891b: cmp dl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141848921: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14184892f: test r14b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141848946: mov byte ptr [rbp - 5], sil
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x141848980: mov dword ptr [rbp - 0x288], edx
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint8_t*)0x7fff001feba8 = 0x0;
    *(uint32_t*)0x7fff001feba8 = 0x0;

    // 0x14184898c: mov qword ptr [rbp - 0x430], rsi
    *(uint8_t*)0x7fff001fea07 = 0x0;
    *(uint8_t*)0x7fff001fea06 = 0x0;
    *(uint8_t*)0x7fff001fea05 = 0x0;
    *(uint8_t*)0x7fff001fea04 = 0x0;
    *(uint8_t*)0x7fff001fea03 = 0x0;
    *(uint8_t*)0x7fff001fea02 = 0x0;
    *(uint8_t*)0x7fff001fea01 = 0x0;
    *(uint64_t*)0x7fff001fea00 = v6280;

    // 0x1418489a5: cmp bl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418489bb: mov qword ptr [rbp - 0x4b8], rcx
    *(uint8_t*)0x7fff001fe97f = 0x0;
    *(uint8_t*)0x7fff001fe97e = 0x0;
    *(uint8_t*)0x7fff001fe97d = 0x0;
    *(uint8_t*)0x7fff001fe97c = 0x0;
    *(uint8_t*)0x7fff001fe97b = 0x0;
    *(uint8_t*)0x7fff001fe97a = 0x0;
    *(uint8_t*)0x7fff001fe979 = 0x0;
    *(uint64_t*)0x7fff001fe978 = v6361;

    // 0x1418489cb: mov dword ptr [rbp - 0x284], r8d
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint32_t*)0x7fff001febac = 0x0;

    // 0x1418489da: mov dword ptr [rbp - 0x264], r8d
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint32_t*)0x7fff001febcc = 0x0;

    // 0x1418489e1: mov qword ptr [rbp - 0x210], r12
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x7f;
    *(uint8_t*)0x7fff001fec24 = 0xff;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x1f;
    *(uint8_t*)0x7fff001fec21 = 0xee;
    *(uint64_t*)0x7fff001fec20 = v2673;

    // 0x1418489f7: cmp dil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418489fd: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141848a18: mov dword ptr [rbp - 0x280], edx
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint8_t*)0x7fff001febb0 = 0x0;
    *(uint32_t*)0x7fff001febb0 = 0x0;

    // 0x141848a21: mov dword ptr [rbp - 0x260], edx
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint8_t*)0x7fff001febd0 = 0x0;
    *(uint32_t*)0x7fff001febd0 = 0x0;

    // 0x141848a3e: mov qword ptr [rbp - 0x440], rdx
    *(uint8_t*)0x7fff001fe9f7 = 0x0;
    *(uint8_t*)0x7fff001fe9f6 = 0x0;
    *(uint8_t*)0x7fff001fe9f5 = 0x0;
    *(uint8_t*)0x7fff001fe9f4 = 0x0;
    *(uint8_t*)0x7fff001fe9f3 = 0x0;
    *(uint8_t*)0x7fff001fe9f2 = 0x0;
    *(uint8_t*)0x7fff001fe9f1 = 0x0;
    *(uint64_t*)0x7fff001fe9f0 = v6561;

    // 0x141848a61: mov qword ptr [rbp - 0x4c0], rdi
    *(uint8_t*)0x7fff001fe977 = 0x0;
    *(uint8_t*)0x7fff001fe976 = 0x0;
    *(uint8_t*)0x7fff001fe975 = 0x0;
    *(uint8_t*)0x7fff001fe974 = 0x0;
    *(uint8_t*)0x7fff001fe973 = 0x0;
    *(uint8_t*)0x7fff001fe972 = 0x0;
    *(uint8_t*)0x7fff001fe971 = 0x0;
    *(uint64_t*)0x7fff001fe970 = v6610;

    // 0x141848a7a: cmp dl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141848a87: mov dword ptr [rbp - 0xac], edi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint32_t*)0x7fff001fed84 = 0x0;

    // 0x141848aac: cmp sil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141848ab2: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141848ac1: mov dword ptr [rbp - 0x48], eax
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint8_t*)0x7fff001fede8 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x141848b12: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141848b1c: mov dword ptr [rbp - 0x258], edi
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint8_t*)0x7fff001febd8 = 0x0;
    *(uint32_t*)0x7fff001febd8 = 0x0;

    // 0x141848b22: cmp sil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141848b37: mov dword ptr [rbp - 0x254], r8d
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint32_t*)0x7fff001febdc = 0x0;

    // 0x141848b61: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141848b66: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141848b72: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141848b89: mov dword ptr [rbp - 0x250], eax
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint8_t*)0x7fff001febe0 = 0x0;
    *(uint32_t*)0x7fff001febe0 = 0x0;

    // 0x141848bab: mov qword ptr [rbp - 0x428], rcx
    *(uint8_t*)0x7fff001fea0f = 0x0;
    *(uint8_t*)0x7fff001fea0e = 0x0;
    *(uint8_t*)0x7fff001fea0d = 0x0;
    *(uint8_t*)0x7fff001fea0c = 0x0;
    *(uint8_t*)0x7fff001fea0b = 0x0;
    *(uint8_t*)0x7fff001fea0a = 0x0;
    *(uint8_t*)0x7fff001fea09 = 0x0;
    *(uint64_t*)0x7fff001fea08 = v7152;

    // 0x141848bc3: mov dword ptr [rbp - 0x27c], edi
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint32_t*)0x7fff001febb4 = 0x0;

    // 0x141848bdd: cmp dl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141848bec: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v7257;

    // 0x141848c16: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141848c1b: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141848c2b: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v7365;

    // 0x141848c85: test sil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141848c8f: mov qword ptr [rbp - 0x3f0], rdi
    *(uint8_t*)0x7fff001fea47 = 0x0;
    *(uint8_t*)0x7fff001fea46 = 0x0;
    *(uint8_t*)0x7fff001fea45 = 0x0;
    *(uint8_t*)0x7fff001fea44 = 0x0;
    *(uint8_t*)0x7fff001fea43 = 0x0;
    *(uint8_t*)0x7fff001fea42 = 0x0;
    *(uint8_t*)0x7fff001fea41 = 0x0;
    *(uint64_t*)0x7fff001fea40 = v7498;

    // 0x141848c96: cmp sil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141848caa: mov qword ptr [rbp - 0x3e8], rsi
    *(uint8_t*)0x7fff001fea4f = 0x0;
    *(uint8_t*)0x7fff001fea4e = 0x0;
    *(uint8_t*)0x7fff001fea4d = 0x0;
    *(uint8_t*)0x7fff001fea4c = 0x0;
    *(uint8_t*)0x7fff001fea4b = 0x0;
    *(uint8_t*)0x7fff001fea4a = 0x0;
    *(uint8_t*)0x7fff001fea49 = 0x0;
    *(uint64_t*)0x7fff001fea48 = v7552;

    // 0x141848cdc: cmp al, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141848ce3: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141848cee: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141848d05: mov qword ptr [rbp - 0x3e0], rax
    *(uint8_t*)0x7fff001fea57 = 0x0;
    *(uint8_t*)0x7fff001fea56 = 0x0;
    *(uint8_t*)0x7fff001fea55 = 0x0;
    *(uint8_t*)0x7fff001fea54 = 0x0;
    *(uint8_t*)0x7fff001fea53 = 0x0;
    *(uint8_t*)0x7fff001fea52 = 0x0;
    *(uint8_t*)0x7fff001fea51 = 0x0;
    *(uint64_t*)0x7fff001fea50 = v7718;

    // 0x141848d42: mov qword ptr [rbp - 0x3d8], rcx
    *(uint8_t*)0x7fff001fea5f = 0x0;
    *(uint8_t*)0x7fff001fea5e = 0x0;
    *(uint8_t*)0x7fff001fea5d = 0x0;
    *(uint8_t*)0x7fff001fea5c = 0x0;
    *(uint8_t*)0x7fff001fea5b = 0x0;
    *(uint8_t*)0x7fff001fea5a = 0x0;
    *(uint8_t*)0x7fff001fea59 = 0x0;
    *(uint64_t*)0x7fff001fea58 = v7786;

    // 0x141848d89: mov byte ptr [rbp - 7], cl
    *(uint8_t*)0x7fff001fee29 = 0x0;

    // 0x141848d8c: cmp dil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141848d93: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141848dab: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v7942;

    // 0x141848dd9: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141848de8: cmp r10b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141848def: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141848e09: mov qword ptr [rbp - 0x2d8], rax
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x0;
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x0;
    *(uint64_t*)0x7fff001feb58 = v8098;

    // 0x141848e36: mov qword ptr [rbp - 0x408], rcx
    *(uint8_t*)0x7fff001fea2f = 0x0;
    *(uint8_t*)0x7fff001fea2e = 0x0;
    *(uint8_t*)0x7fff001fea2d = 0x0;
    *(uint8_t*)0x7fff001fea2c = 0x0;
    *(uint8_t*)0x7fff001fea2b = 0x0;
    *(uint8_t*)0x7fff001fea2a = 0x0;
    *(uint8_t*)0x7fff001fea29 = 0x0;
    *(uint64_t*)0x7fff001fea28 = v8153;

    // 0x141848e5c: test bl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141848e67: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141848e79: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v8271;

    // 0x141848e9d: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141848eb0: cmp r8b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141848eb8: test r8b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141848ed0: mov qword ptr [rbp - 0x2f0], rax
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint64_t*)0x7fff001feb40 = v8428;

    // 0x141848f54: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141848f5a: mov qword ptr [rbp - 0x398], rdx
    *(uint8_t*)0x7fff001fea9f = 0x0;
    *(uint8_t*)0x7fff001fea9e = 0x0;
    *(uint8_t*)0x7fff001fea9d = 0x0;
    *(uint8_t*)0x7fff001fea9c = 0x0;
    *(uint8_t*)0x7fff001fea9b = 0x0;
    *(uint8_t*)0x7fff001fea9a = 0x0;
    *(uint8_t*)0x7fff001fea99 = 0x0;
    *(uint64_t*)0x7fff001fea98 = v8597;

    // 0x141848f64: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v8610;

    // 0x141848f72: mov qword ptr [rbp - 0x1b0], r11
    *(uint64_t*)0x7fff001fec80 = v8457;

    // 0x141848f9b: mov qword ptr [rbp - 0x1b8], r9
    *(uint64_t*)0x7fff001fec78 = v8551;

    // 0x141848fb3: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141848fb9: mov qword ptr [rbp - 0x390], rdx
    *(uint8_t*)0x7fff001feaa7 = 0x0;
    *(uint8_t*)0x7fff001feaa6 = 0x0;
    *(uint8_t*)0x7fff001feaa5 = 0x0;
    *(uint8_t*)0x7fff001feaa4 = 0x0;
    *(uint8_t*)0x7fff001feaa3 = 0x0;
    *(uint8_t*)0x7fff001feaa2 = 0x0;
    *(uint8_t*)0x7fff001feaa1 = 0x0;
    *(uint64_t*)0x7fff001feaa0 = v8727;

    // 0x141848fc3: mov dword ptr [rbp - 0xc0], ecx
    *(uint32_t*)0x7fff001fed70 = 0x1;

    // 0x141849003: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141849009: mov qword ptr [rbp - 0x380], rdx
    *(uint8_t*)0x7fff001feab7 = 0x0;
    *(uint8_t*)0x7fff001feab6 = 0x0;
    *(uint8_t*)0x7fff001feab5 = 0x0;
    *(uint8_t*)0x7fff001feab4 = 0x0;
    *(uint8_t*)0x7fff001feab3 = 0x0;
    *(uint8_t*)0x7fff001feab2 = 0x0;
    *(uint8_t*)0x7fff001feab1 = 0x0;
    *(uint64_t*)0x7fff001feab0 = v8829;

    // 0x141849013: mov dword ptr [rbp - 0xb8], ecx
    *(uint32_t*)0x7fff001fed78 = 0x1;

    // 0x141849037: mov dword ptr [rbp - 0x25c], edx
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint32_t*)0x7fff001febd4 = 0x0;

    // 0x141849058: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141849070: mov qword ptr [rbp - 0x420], r8
    *(uint8_t*)0x7fff001fea17 = 0x0;
    *(uint8_t*)0x7fff001fea16 = 0x0;
    *(uint8_t*)0x7fff001fea15 = 0x0;
    *(uint8_t*)0x7fff001fea14 = 0x0;
    *(uint8_t*)0x7fff001fea13 = 0x0;
    *(uint8_t*)0x7fff001fea12 = 0x0;
    *(uint8_t*)0x7fff001fea11 = 0x0;
    *(uint64_t*)0x7fff001fea10 = v8973;

    // 0x141849087: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14184908c: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14184909a: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x1418490ce: mov qword ptr [rbp - 0x3b8], rax
    *(uint8_t*)0x7fff001fea7f = 0x0;
    *(uint8_t*)0x7fff001fea7e = 0x0;
    *(uint8_t*)0x7fff001fea7d = 0x0;
    *(uint8_t*)0x7fff001fea7c = 0x0;
    *(uint8_t*)0x7fff001fea7b = 0x0;
    *(uint8_t*)0x7fff001fea7a = 0x0;
    *(uint8_t*)0x7fff001fea79 = 0x0;
    *(uint64_t*)0x7fff001fea78 = v9127;

    // 0x1418490e7: test sil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418490f0: mov dword ptr [rbp - 0x294], ebx
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint32_t*)0x7fff001feb9c = 0x0;

    // 0x1418490f6: cmp sil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141849100: mov qword ptr [rbp - 0x490], r8
    *(uint8_t*)0x7fff001fe9a7 = 0x0;
    *(uint8_t*)0x7fff001fe9a6 = 0x0;
    *(uint8_t*)0x7fff001fe9a5 = 0x0;
    *(uint8_t*)0x7fff001fe9a4 = 0x0;
    *(uint8_t*)0x7fff001fe9a3 = 0x0;
    *(uint8_t*)0x7fff001fe9a2 = 0x0;
    *(uint8_t*)0x7fff001fe9a1 = 0x0;
    *(uint64_t*)0x7fff001fe9a0 = v9202;

    // 0x141849113: mov dword ptr [rbp - 0x290], esi
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint8_t*)0x7fff001feba0 = 0x0;
    *(uint32_t*)0x7fff001feba0 = 0x0;

    // 0x14184911f: mov dword ptr [rbp - 0x244], esi
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint32_t*)0x7fff001febec = 0x0;

    // 0x141849140: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141849151: cmp al, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141849159: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141849170: mov dword ptr [rbp - 0x28c], eax
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint32_t*)0x7fff001feba4 = 0x0;

    // 0x141849179: mov dword ptr [rbp - 0x240], eax
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint8_t*)0x7fff001febf0 = 0x0;
    *(uint32_t*)0x7fff001febf0 = 0x0;

    // 0x1418491a7: mov qword ptr [rbp - 0x3a0], rcx
    *(uint8_t*)0x7fff001fea97 = 0x0;
    *(uint8_t*)0x7fff001fea96 = 0x0;
    *(uint8_t*)0x7fff001fea95 = 0x0;
    *(uint8_t*)0x7fff001fea94 = 0x0;
    *(uint8_t*)0x7fff001fea93 = 0x0;
    *(uint8_t*)0x7fff001fea92 = 0x0;
    *(uint8_t*)0x7fff001fea91 = 0x0;
    *(uint64_t*)0x7fff001fea90 = v9479;

    // 0x1418491d8: mov byte ptr [rbp - 6], bl
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x1418491db: cmp dl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418491e0: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418491f4: mov dword ptr [rbp - 0xa0], edi
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint8_t*)0x7fff001fed90 = 0x0;
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x14184921f: cmp al, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141849226: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141849231: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141849250: mov dword ptr [rbp - 0x9c], eax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint32_t*)0x7fff001fed94 = 0x0;

    // 0x141849276: mov dword ptr [rbp - 0x23c], ecx
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint32_t*)0x7fff001febf4 = 0x0;

    // 0x141849291: mov dword ptr [rbp - 0x270], esi
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint8_t*)0x7fff001febc0 = 0x0;
    *(uint32_t*)0x7fff001febc0 = 0x0;

    // 0x1418492a9: cmp dl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418492b9: mov dword ptr [rbp - 0xa8], r8d
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint8_t*)0x7fff001fed88 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x1418492df: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418492e4: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418492fc: mov dword ptr [rbp - 0xa4], eax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint32_t*)0x7fff001fed8c = 0x0;

    // 0x141849320: mov qword ptr [rbp - 0x3d0], rdx
    *(uint8_t*)0x7fff001fea67 = 0x0;
    *(uint8_t*)0x7fff001fea66 = 0x0;
    *(uint8_t*)0x7fff001fea65 = 0x0;
    *(uint8_t*)0x7fff001fea64 = 0x0;
    *(uint8_t*)0x7fff001fea63 = 0x0;
    *(uint8_t*)0x7fff001fea62 = 0x0;
    *(uint8_t*)0x7fff001fea61 = 0x0;
    *(uint64_t*)0x7fff001fea60 = v10108;

    // 0x141849345: mov qword ptr [rbp - 0x448], rsi
    *(uint8_t*)0x7fff001fe9ef = 0x0;
    *(uint8_t*)0x7fff001fe9ee = 0x0;
    *(uint8_t*)0x7fff001fe9ed = 0x0;
    *(uint8_t*)0x7fff001fe9ec = 0x0;
    *(uint8_t*)0x7fff001fe9eb = 0x0;
    *(uint8_t*)0x7fff001fe9ea = 0x0;
    *(uint8_t*)0x7fff001fe9e9 = 0x0;
    *(uint64_t*)0x7fff001fe9e8 = v10157;

    // 0x141849357: cmp cl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141849365: mov qword ptr [rbp - 0x2d0], r8
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint64_t*)0x7fff001feb60 = v10219;

    // 0x141849391: cmp dil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141849397: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418493b3: mov qword ptr [rbp - 0x2c8], rax
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v10336;

    // 0x1418493d0: mov qword ptr [rbp - 0x388], rcx
    *(uint8_t*)0x7fff001feaaf = 0x0;
    *(uint8_t*)0x7fff001feaae = 0x0;
    *(uint8_t*)0x7fff001feaad = 0x0;
    *(uint8_t*)0x7fff001feaac = 0x0;
    *(uint8_t*)0x7fff001feaab = 0x0;
    *(uint8_t*)0x7fff001feaaa = 0x0;
    *(uint8_t*)0x7fff001feaa9 = 0x0;
    *(uint64_t*)0x7fff001feaa8 = v10373;

    // 0x141849408: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141849412: mov byte ptr [rbp - 4], sil
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x141849416: cmp dil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14184942c: mov qword ptr [rbp - 0x2a8], r9
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint64_t*)0x7fff001feb88 = v10515;

    // 0x14184945a: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14184945f: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14184946b: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14184948f: mov qword ptr [rbp - 0x2a0], rax
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v10675;

    // 0x1418494b8: mov qword ptr [rbp - 0x400], rcx
    *(uint8_t*)0x7fff001fea37 = 0x0;
    *(uint8_t*)0x7fff001fea36 = 0x0;
    *(uint8_t*)0x7fff001fea35 = 0x0;
    *(uint8_t*)0x7fff001fea34 = 0x0;
    *(uint8_t*)0x7fff001fea33 = 0x0;
    *(uint8_t*)0x7fff001fea32 = 0x0;
    *(uint8_t*)0x7fff001fea31 = 0x0;
    *(uint64_t*)0x7fff001fea30 = v10728;

    // 0x1418494da: mov dword ptr [rbp - 0x278], ebx
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint8_t*)0x7fff001febb8 = 0x0;
    *(uint32_t*)0x7fff001febb8 = 0x0;

    // 0x1418494f2: cmp r8b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14184950f: mov qword ptr [rbp - 0x2e8], r8
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint64_t*)0x7fff001feb48 = v10847;

    // 0x14184952a: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14184952f: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14184953f: mov qword ptr [rbp - 0x2e0], rax
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint64_t*)0x7fff001feb50 = v10944;

    // 0x141849573: mov qword ptr [rbp - 0x3a8], rcx
    *(uint8_t*)0x7fff001fea8f = 0x0;
    *(uint8_t*)0x7fff001fea8e = 0x0;
    *(uint8_t*)0x7fff001fea8d = 0x0;
    *(uint8_t*)0x7fff001fea8c = 0x0;
    *(uint8_t*)0x7fff001fea8b = 0x0;
    *(uint8_t*)0x7fff001fea8a = 0x0;
    *(uint8_t*)0x7fff001fea89 = 0x0;
    *(uint64_t*)0x7fff001fea88 = v11004;

    // 0x141849596: mov dword ptr [rbp - 0x268], esi
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint8_t*)0x7fff001febc8 = 0x0;
    *(uint32_t*)0x7fff001febc8 = 0x0;

    // 0x1418495ae: cmp r8b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418495cb: mov qword ptr [rbp - 0x2c0], r8
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v11123;

    // 0x1418495e6: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418495eb: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418495fb: mov qword ptr [rbp - 0x2b8], rax
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint64_t*)0x7fff001feb78 = v11220;

    // 0x141849682: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141849688: mov qword ptr [rbp - 0x378], rdx
    *(uint8_t*)0x7fff001feabf = 0x0;
    *(uint8_t*)0x7fff001feabe = 0x0;
    *(uint8_t*)0x7fff001feabd = 0x0;
    *(uint8_t*)0x7fff001feabc = 0x0;
    *(uint8_t*)0x7fff001feabb = 0x0;
    *(uint8_t*)0x7fff001feaba = 0x0;
    *(uint8_t*)0x7fff001feab9 = 0x0;
    *(uint64_t*)0x7fff001feab8 = v11391;

    // 0x141849694: mov dword ptr [rbp - 0x230], ecx
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint8_t*)0x7fff001fec00 = 0x1;
    *(uint32_t*)0x7fff001fec00 = 0x1;

    // 0x1418496c9: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v11365;

    // 0x1418496db: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418496e1: mov qword ptr [rbp - 0x370], rdx
    *(uint8_t*)0x7fff001feac7 = 0x0;
    *(uint8_t*)0x7fff001feac6 = 0x0;
    *(uint8_t*)0x7fff001feac5 = 0x0;
    *(uint8_t*)0x7fff001feac4 = 0x0;
    *(uint8_t*)0x7fff001feac3 = 0x0;
    *(uint8_t*)0x7fff001feac2 = 0x0;
    *(uint8_t*)0x7fff001feac1 = 0x0;
    *(uint64_t*)0x7fff001feac0 = v11508;

    // 0x1418496ed: mov dword ptr [rbp - 0x238], ecx
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint8_t*)0x7fff001febf8 = 0x1;
    *(uint32_t*)0x7fff001febf8 = 0x1;

    // 0x14184972e: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141849734: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v11607;

    // 0x141849743: mov dword ptr [rbp - 0x234], ecx
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x1;
    *(uint32_t*)0x7fff001febfc = 0x1;

    // 0x141849778: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v11674;

    // 0x1418497c3: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v11768;

    // 0x141849814: mov r8d, r10d
    *(bytes<0>*)<sym> = t515;

    // 0x14184981c: and r8d, edi
    *(bytes<0>*)<sym> = t516;

    // 0x14184981f: lea eax, [rsi + r10]
    *(bytes<0>*)<sym> = t517;

    // 0x141849823: and eax, edi
    *(bytes<0>*)<sym> = t518;

    // 0x14184982d: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t519;
    *(uint8_t*)0x7fff001fee16 = t520;
    *(uint8_t*)0x7fff001fee15 = t521;
    *(uint8_t*)0x7fff001fee14 = t522;
    *(uint8_t*)0x7fff001fee13 = t523;
    *(uint8_t*)0x7fff001fee12 = t524;
    *(uint8_t*)0x7fff001fee11 = t525;
    *(uint64_t*)0x7fff001fee10 = v11829;

    // 0x14184983c: mov edi, r9d
    *(bytes<0>*)<sym> = t526;

    // 0x14184983f: and edi, ebx
    *(bytes<0>*)<sym> = t527;

    // 0x141849849: cmp r8d, eax
    *(bytes<0>*)<sym> = t528;

    // 0x14184984f: add r11d, ebx
    *(bytes<0>*)<sym> = t529;

    // 0x141849852: add r9d, r11d
    *(bytes<0>*)<sym> = t530;

    // 0x141849867: add r10d, esi
    *(bytes<0>*)<sym> = t531;

    // 0x14184986a: and r8d, r15d
    *(bytes<0>*)<sym> = t532;

    // 0x141849870: cmp edi, r8d
    *(bytes<0>*)<sym> = t533;

    // 0x14184987c: test r11d, 0x7ffffff
    *(bytes<0>*)<sym> = t534;

    // 0x141849886: and ecx, ebx
    *(bytes<0>*)<sym> = t535;

    // 0x141849888: or ecx, r9d
    *(bytes<0>*)<sym> = t536;

    // 0x14184988b: add ecx, r10d
    *(bytes<0>*)<sym> = t537;

    // 0x14184990b: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v12164;

    // 0x141849948: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v12247;

    // 0x14184995e: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141849964: mov dword ptr [rbp - 0x22c], edx
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x1;
    *(uint32_t*)0x7fff001fec04 = 0x1;

    // 0x14184997a: mov qword ptr [rbp - 0x1a8], rbx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint64_t*)0x7fff001fec88 = v12087;

    // 0x1418499a3: mov qword ptr [rbp - 0x1a0], r10
    *(uint8_t*)0x7fff001fec97 = 0x44;
    *(uint8_t*)0x7fff001fec96 = 0x2f;
    *(uint8_t*)0x7fff001fec95 = 0xac;
    *(uint8_t*)0x7fff001fec94 = 0xc6;
    *(uint64_t*)0x7fff001fec90 = v12273;

    // 0x1418499b6: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418499be: mov dword ptr [rbp - 0x228], ecx
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint8_t*)0x7fff001fec08 = 0x1;
    *(uint32_t*)0x7fff001fec08 = 0x1;

    // 0x141849a05: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141849a0d: mov dword ptr [rbp - 0x224], ecx
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x1;
    *(uint32_t*)0x7fff001fec0c = 0x1;

    // 0x141849a72: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v12610;

    // 0x141849a83: cmp rax, rcx
    *(bytes<0>*)<sym> = t538;

    // 0x141849a89: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = t539;
    *(uint8_t*)0x7fff001fee2f = t539;

    // 0x141849abb: mov qword ptr [rbp - 0x198], r15
    *(uint8_t*)0x7fff001fec9f = t540;
    *(uint8_t*)0x7fff001fec9e = t541;
    *(uint8_t*)0x7fff001fec9d = t542;
    *(uint8_t*)0x7fff001fec9c = t543;
    *(uint8_t*)0x7fff001fec9b = t544;
    *(uint8_t*)0x7fff001fec9a = t545;
    *(uint8_t*)0x7fff001fec99 = t546;
    *(uint64_t*)0x7fff001fec98 = v12606;

    // 0x141849acc: cmp r9, rax
    *(bytes<0>*)<sym> = t547;

    // 0x141849ad2: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = t548;
    *(uint8_t*)0x7fff001fee2e = t548;

    // 0x141849b01: mov eax, ebx
    *(bytes<0>*)<sym> = t549;

    // 0x141849b14: cmp r9, rcx
    *(bytes<0>*)<sym> = t550;

    // 0x141849b1a: mov dword ptr [rbp - 0x220], edx
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint8_t*)0x7fff001fec10 = t551;
    *(uint32_t*)0x7fff001fec10 = t552;

    // 0x141849b33: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v12120;

    // 0x141849bcf: movzx ecx, al
    *(bytes<0>*)<sym> = t553;
    *(bytes<0>*)<sym> = t554;

    // 0x141849bd2: and ecx, edx
    *(bytes<0>*)<sym> = t555;

    // 0x141849bd4: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t556;
    *(uint8_t*)0x7fff001fede6 = t557;
    *(uint8_t*)0x7fff001fede5 = t558;
    *(uint8_t*)0x7fff001fede4 = t559;
    *(uint8_t*)0x7fff001fede3 = t560;
    *(uint8_t*)0x7fff001fede2 = t561;
    *(uint8_t*)0x7fff001fede1 = t562;
    *(uint64_t*)0x7fff001fede0 = v12982;

    // 0x141849bdb: or esi, ecx
    *(bytes<0>*)<sym> = t563;

    // 0x141849c68: mov qword ptr [rbp - 0x4a8], rdx
    *(uint8_t*)0x7fff001fe98f = 0x0;
    *(uint8_t*)0x7fff001fe98e = 0x0;
    *(uint8_t*)0x7fff001fe98d = 0x7f;
    *(uint8_t*)0x7fff001fe98c = 0xff;
    *(uint8_t*)0x7fff001fe98b = 0x0;
    *(uint8_t*)0x7fff001fe98a = 0x1f;
    *(uint8_t*)0x7fff001fe989 = 0xf0;
    *(uint64_t*)0x7fff001fe988 = v13181;

    // 0x141849cbb: mov qword ptr [rbp - 0x4a0], rcx
    *(uint8_t*)0x7fff001fe997 = 0x0;
    *(uint8_t*)0x7fff001fe996 = 0x0;
    *(uint8_t*)0x7fff001fe995 = 0x0;
    *(uint8_t*)0x7fff001fe994 = 0x1;
    *(uint8_t*)0x7fff001fe993 = 0x40;
    *(uint8_t*)0x7fff001fe992 = 0x4;
    *(uint8_t*)0x7fff001fe991 = 0x77;
    *(uint64_t*)0x7fff001fe990 = v13268;

    // 0x141849cc9: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v13289;

    // 0x141849cd1: mov qword ptr [rbp - 0x458], r15
    *(uint8_t*)0x7fff001fe9df = 0x0;
    *(uint8_t*)0x7fff001fe9de = 0x0;
    *(uint8_t*)0x7fff001fe9dd = 0x0;
    *(uint8_t*)0x7fff001fe9dc = 0x0;
    *(uint8_t*)0x7fff001fe9db = 0x0;
    *(uint8_t*)0x7fff001fe9da = 0x0;
    *(uint8_t*)0x7fff001fe9d9 = 0x0;
    *(uint64_t*)0x7fff001fe9d8 = v13304;

    // 0x141849ce5: mov dword ptr [rbp - 0x274], eax
    *(uint8_t*)0x7fff001febbf = 0xcf;
    *(uint8_t*)0x7fff001febbe = 0x56;
    *(uint8_t*)0x7fff001febbd = 0xe7;
    *(uint8_t*)0x7fff001febbc = 0x22;
    *(uint32_t*)0x7fff001febbc = 0xcf56e722;

    // 0x141849cef: mov qword ptr [rbp - 0x468], rsi
    *(uint8_t*)0x7fff001fe9cf = 0x0;
    *(uint8_t*)0x7fff001fe9ce = 0x0;
    *(uint8_t*)0x7fff001fe9cd = 0x0;
    *(uint8_t*)0x7fff001fe9cc = 0x0;
    *(uint8_t*)0x7fff001fe9cb = 0x0;
    *(uint8_t*)0x7fff001fe9ca = 0x0;
    *(uint8_t*)0x7fff001fe9c9 = 0x0;
    *(uint64_t*)0x7fff001fe9c8 = v13343;

    // 0x141849cfa: mov qword ptr [rbp - 0x480], r9
    *(uint8_t*)0x7fff001fe9b7 = 0x0;
    *(uint8_t*)0x7fff001fe9b6 = 0x0;
    *(uint8_t*)0x7fff001fe9b5 = 0x0;
    *(uint8_t*)0x7fff001fe9b4 = 0x0;
    *(uint8_t*)0x7fff001fe9b3 = 0x0;
    *(uint8_t*)0x7fff001fe9b2 = 0x0;
    *(uint8_t*)0x7fff001fe9b1 = 0x0;
    *(uint64_t*)0x7fff001fe9b0 = v13358;

    // 0x141849d05: mov qword ptr [rbp - 0x478], r10
    *(uint8_t*)0x7fff001fe9bf = 0x0;
    *(uint8_t*)0x7fff001fe9be = 0x0;
    *(uint8_t*)0x7fff001fe9bd = 0x0;
    *(uint8_t*)0x7fff001fe9bc = 0x0;
    *(uint8_t*)0x7fff001fe9bb = 0x0;
    *(uint8_t*)0x7fff001fe9ba = 0x0;
    *(uint8_t*)0x7fff001fe9b9 = 0x0;
    *(uint64_t*)0x7fff001fe9b8 = v13373;

    // 0x141849d10: mov qword ptr [rbp - 0x470], r14
    *(uint8_t*)0x7fff001fe9c7 = 0x0;
    *(uint8_t*)0x7fff001fe9c6 = 0x0;
    *(uint8_t*)0x7fff001fe9c5 = 0x0;
    *(uint8_t*)0x7fff001fe9c4 = 0x0;
    *(uint8_t*)0x7fff001fe9c3 = 0x0;
    *(uint8_t*)0x7fff001fe9c2 = 0x0;
    *(uint8_t*)0x7fff001fe9c1 = 0x0;
    *(uint64_t*)0x7fff001fe9c0 = v13388;

    // 0x141849d1b: mov qword ptr [rbp - 0x488], rbx
    *(uint8_t*)0x7fff001fe9af = 0x0;
    *(uint8_t*)0x7fff001fe9ae = 0x0;
    *(uint8_t*)0x7fff001fe9ad = 0x0;
    *(uint8_t*)0x7fff001fe9ac = 0x0;
    *(uint8_t*)0x7fff001fe9ab = 0x0;
    *(uint8_t*)0x7fff001fe9aa = 0x0;
    *(uint8_t*)0x7fff001fe9a9 = 0x0;
    *(uint64_t*)0x7fff001fe9a8 = v13403;

    // 0x141849d26: mov qword ptr [rbp - 0x498], r8
    *(uint8_t*)0x7fff001fe99f = 0x0;
    *(uint8_t*)0x7fff001fe99e = 0x0;
    *(uint8_t*)0x7fff001fe99d = 0x0;
    *(uint8_t*)0x7fff001fe99c = 0x0;
    *(uint8_t*)0x7fff001fe99b = 0x0;
    *(uint8_t*)0x7fff001fe99a = 0x0;
    *(uint8_t*)0x7fff001fe999 = 0x0;
    *(uint64_t*)0x7fff001fe998 = v13418;

    // 0x141849d4d: mov ebx, ecx
    *(bytes<0>*)<sym> = t564;

    // 0x141849d4f: and ebx, edx
    *(bytes<0>*)<sym> = t565;

    // 0x141849d58: add edi, r8d
    *(bytes<0>*)<sym> = t566;

    // 0x141849d5b: and r8d, edx
    *(bytes<0>*)<sym> = t567;

    // 0x141849d5e: and edi, edx
    *(bytes<0>*)<sym> = t568;

    // 0x141849d67: cmp r8d, edi
    *(bytes<0>*)<sym> = t569;

    // 0x141849d6d: add r9d, edx
    *(bytes<0>*)<sym> = t570;

    // 0x141849d70: add ecx, r9d
    *(bytes<0>*)<sym> = t571;

    // 0x141849d76: and r8d, esi
    *(bytes<0>*)<sym> = t572;

    // 0x141849d79: cmp ebx, r8d
    *(bytes<0>*)<sym> = t573;

    // 0x141849d7f: test r9d, r9d
    *(bytes<0>*)<sym> = v13529;

    // 0x141849d8f: test edi, edi
    *(bytes<0>*)<sym> = v13502;

    // 0x141849d94: lea ebx, [rax + rcx]
    *(bytes<0>*)<sym> = t574;

    // 0x141849d97: test ebx, 0x7fffffff
    *(bytes<0>*)<sym> = t575;

    // 0x141849dcc: movzx ecx, dl
    *(bytes<0>*)<sym> = t576;
    *(bytes<0>*)<sym> = t577;

    // 0x141849def: mov qword ptr [rbp - 0x368], r15
    *(uint8_t*)0x7fff001feacf = t578;
    *(uint8_t*)0x7fff001feace = t579;
    *(uint8_t*)0x7fff001feacd = t580;
    *(uint8_t*)0x7fff001feacc = t581;
    *(uint8_t*)0x7fff001feacb = t582;
    *(uint8_t*)0x7fff001feaca = t583;
    *(uint8_t*)0x7fff001feac9 = t584;
    *(uint64_t*)0x7fff001feac8 = v13733;

    // 0x141849dfa: mov ebx, r15d
    *(bytes<0>*)<sym> = t585;

    // 0x141849f9c: movzx esi, r15b
    *(bytes<0>*)<sym> = t586;

    // 0x141849fa0: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t587;
    *(uint8_t*)0x7fff001fee1e = t588;
    *(uint8_t*)0x7fff001fee1d = t589;
    *(uint8_t*)0x7fff001fee1c = t590;
    *(uint8_t*)0x7fff001fee1b = t591;
    *(uint8_t*)0x7fff001fee1a = t592;
    *(uint8_t*)0x7fff001fee19 = t593;
    *(uint64_t*)0x7fff001fee18 = v14254;

    // 0x141849fb5: mov qword ptr [rbp - 0x190], r8
    *(uint8_t*)0x7fff001feca7 = t594;
    *(uint8_t*)0x7fff001feca6 = t595;
    *(uint8_t*)0x7fff001feca5 = t596;
    *(uint8_t*)0x7fff001feca4 = t597;
    *(uint8_t*)0x7fff001feca3 = t598;
    *(uint8_t*)0x7fff001feca2 = t599;
    *(uint8_t*)0x7fff001feca1 = t600;
    *(uint64_t*)0x7fff001feca0 = v14271;

    // 0x141849ffd: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x1b75c85c6117d99;

    // 0x14184a062: mov qword ptr [rbp - 0x200], r10
    *(uint8_t*)0x7fff001fec37 = 0x43;
    *(uint8_t*)0x7fff001fec36 = 0x3d;
    *(uint8_t*)0x7fff001fec35 = 0xa3;
    *(uint8_t*)0x7fff001fec34 = 0xbf;
    *(uint8_t*)0x7fff001fec33 = 0x64;
    *(uint8_t*)0x7fff001fec32 = 0xb6;
    *(uint8_t*)0x7fff001fec31 = 0xdc;
    *(uint64_t*)0x7fff001fec30 = v14470;

    // 0x14184a1cd: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v14374;

    // 0x14184a1fb: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v14930;

    // 0x14184a212: cmp rdi, rcx
    *(bytes<0>*)<sym> = t601;

    // 0x14184a218: mov dword ptr [rbp - 0x21c], ebx
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = t602;
    *(uint32_t*)0x7fff001fec14 = t603;

    // 0x14184a25c: cmp r11, rcx
    *(bytes<0>*)<sym> = t604;

    // 0x14184a263: mov dword ptr [rbp - 0x218], edi
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint8_t*)0x7fff001fec18 = t605;
    *(uint32_t*)0x7fff001fec18 = t606;

    // 0x14184a276: mov qword ptr [rbp - 0x3b0], r9
    *(uint8_t*)0x7fff001fea87 = t607;
    *(uint8_t*)0x7fff001fea86 = t608;
    *(uint8_t*)0x7fff001fea85 = t609;
    *(uint8_t*)0x7fff001fea84 = t610;
    *(uint8_t*)0x7fff001fea83 = t611;
    *(uint8_t*)0x7fff001fea82 = t612;
    *(uint8_t*)0x7fff001fea81 = t613;
    *(uint64_t*)0x7fff001fea80 = v14982;

    // 0x14184a2b1: cmp r12, rcx
    *(bytes<0>*)<sym> = t614;

    // 0x14184a2b8: mov dword ptr [rbp - 0x214], edi
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = t615;
    *(uint32_t*)0x7fff001fec1c = t616;

    // 0x14184a2ed: mov qword ptr [rbp - 0x1f8], r12
    *(uint8_t*)0x7fff001fec3f = t617;
    *(uint8_t*)0x7fff001fec3e = t618;
    *(uint8_t*)0x7fff001fec3d = t619;
    *(uint8_t*)0x7fff001fec3c = t620;
    *(uint8_t*)0x7fff001fec3b = t621;
    *(uint8_t*)0x7fff001fec3a = t622;
    *(uint8_t*)0x7fff001fec39 = t623;
    *(uint64_t*)0x7fff001fec38 = v15226;

    // 0x14184a344: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v15332;

    // 0x14184a3a8: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v15464;

    // 0x14184a400: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v15598;

    // 0x14184a40b: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = t624;
    *(uint8_t*)0x7fff001fed0e = t625;
    *(uint8_t*)0x7fff001fed0d = t626;
    *(uint8_t*)0x7fff001fed0c = t627;
    *(uint8_t*)0x7fff001fed0b = t628;
    *(uint8_t*)0x7fff001fed0a = t629;
    *(uint8_t*)0x7fff001fed09 = t630;
    *(uint64_t*)0x7fff001fed08 = v15620;

    // 0x14184a490: mov dword ptr [rbp - 0x1c0], r10d
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint32_t*)0x7fff001fec70 = 0x0;

    // 0x14184a4a5: mov qword ptr [rbp - 0x1b8], r10
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v15793;

    // 0x14184a4b4: cmp edx, esi
    *(bytes<0>*)<sym> = 0x1766ac9b;

    // 0x14184a4ba: mov qword ptr [rbp - 0x1b0], r11
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v15836;

    // 0x14184a4d9: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x9766ac9b;

    // 0x14184a4e4: cmp r15d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14184a4ef: mov dword ptr [rbp - 0x1a8], edx
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint32_t*)0x7fff001fec88 = 0x0;

    // 0x14184a500: cmp r15d, r10d
    *(bytes<0>*)<sym> = 0x1;

    // 0x14184a503: mov qword ptr [rbp - 0x190], r15
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x17;
    *(uint8_t*)0x7fff001feca2 = 0x66;
    *(uint8_t*)0x7fff001feca1 = 0xac;
    *(uint64_t*)0x7fff001feca0 = v15757;

    // 0x14184a517: mov qword ptr [rbp - 0x198], r10
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x35;
    *(uint8_t*)0x7fff001fec9a = 0x9c;
    *(uint8_t*)0x7fff001fec99 = 0x7;
    *(uint64_t*)0x7fff001fec98 = v15975;

    // 0x14184a52a: mov dword ptr [rbp - 0x1a0], edx
    *(uint8_t*)0x7fff001fec93 = 0x35;
    *(uint8_t*)0x7fff001fec92 = 0x9c;
    *(uint8_t*)0x7fff001fec91 = 0x7;
    *(uint32_t*)0x7fff001fec90 = 0x359c079d;

    // 0x14184a556: cmp r8d, 0x1f
    *(bytes<0>*)<sym> = 0x359c079e;

    // 0x14184a55e: cmp ebx, 0x4a63f863
    *(bytes<0>*)<sym> = 0xb59c079e;

    // 0x14184a572: test r10d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x4a63f860;

    // 0x14184a57f: cmp r11d, r8d
    *(bytes<0>*)<sym> = 0xca63f860;

    // 0x14184a6a6: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t631;
    *(uint8_t*)0x7fff001fecf6 = t632;
    *(uint8_t*)0x7fff001fecf5 = t633;
    *(uint8_t*)0x7fff001fecf4 = t634;
    *(uint8_t*)0x7fff001fecf3 = t635;
    *(uint8_t*)0x7fff001fecf2 = t636;
    *(uint8_t*)0x7fff001fecf1 = t637;
    *(uint64_t*)0x7fff001fecf0 = v16510;

    // 0x14184a71c: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v16629;

    // 0x14184a766: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v16649;

    // 0x14184a76d: mov qword ptr [rbp - 0x1f0], rcx
    *(uint8_t*)0x7fff001fec47 = t638;
    *(uint8_t*)0x7fff001fec46 = t639;
    *(uint8_t*)0x7fff001fec45 = t640;
    *(uint8_t*)0x7fff001fec44 = t641;
    *(uint8_t*)0x7fff001fec43 = t642;
    *(uint8_t*)0x7fff001fec42 = t643;
    *(uint8_t*)0x7fff001fec41 = t644;
    *(uint64_t*)0x7fff001fec40 = v16723;

    // 0x14184a78d: movzx esi, dl
    *(bytes<0>*)<sym> = t645;
    *(bytes<0>*)<sym> = t646;

    // 0x14184a790: and esi, 1
    *(bytes<0>*)<sym> = t647;

    // 0x14184a796: mov qword ptr [rbp - 0x150], r12
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v16768;

    // 0x14184a7b0: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t648;
    *(uint8_t*)0x7fff001fee16 = t649;
    *(uint8_t*)0x7fff001fee15 = t650;
    *(uint8_t*)0x7fff001fee14 = t651;
    *(uint8_t*)0x7fff001fee13 = t652;
    *(uint8_t*)0x7fff001fee12 = t653;
    *(uint8_t*)0x7fff001fee11 = t654;
    *(uint64_t*)0x7fff001fee10 = v16797;

    // 0x14184a7e8: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v16855;

    // 0x14184a7f2: mov qword ptr [rbp - 0x1e8], r8
    *(uint8_t*)0x7fff001fec4f = t655;
    *(uint8_t*)0x7fff001fec4e = t656;
    *(uint8_t*)0x7fff001fec4d = t657;
    *(uint8_t*)0x7fff001fec4c = t658;
    *(uint8_t*)0x7fff001fec4b = t659;
    *(uint8_t*)0x7fff001fec4a = t660;
    *(uint8_t*)0x7fff001fec49 = t661;
    *(uint64_t*)0x7fff001fec48 = v16879;

    // 0x14184a846: mov qword ptr [rbp - 0x1e0], r8
    *(uint8_t*)0x7fff001fec57 = t662;
    *(uint8_t*)0x7fff001fec56 = t663;
    *(uint8_t*)0x7fff001fec55 = t664;
    *(uint8_t*)0x7fff001fec54 = t665;
    *(uint8_t*)0x7fff001fec53 = t666;
    *(uint8_t*)0x7fff001fec52 = t667;
    *(uint8_t*)0x7fff001fec51 = t668;
    *(uint64_t*)0x7fff001fec50 = v16950;

    // 0x14184a861: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v16975;

    // 0x14184a8db: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v17107;

    // 0x14184a8ec: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v17131;

    // 0x14184a960: mov ebx, dword ptr [rbp - 0x218]
    *(bytes<0>*)<sym> = t606;

    // 0x14184a966: and ebx, dword ptr [rbp - 0x214]
    *(bytes<0>*)<sym> = t669;

    // 0x14184a96c: mov eax, dword ptr [rbp - 0x21c]
    *(bytes<0>*)<sym> = t603;

    // 0x14184a976: mov eax, dword ptr [rbp - 0x220]
    *(bytes<0>*)<sym> = t552;

    // 0x14184a982: movzx eax, al
    *(bytes<0>*)<sym> = t670;
    *(bytes<0>*)<sym> = t671;

    // 0x14184a9e0: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v17347;

    // 0x14184a9f1: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v17464;

    // 0x14184a9fb: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v17483;

    // 0x14184aa5a: mov qword ptr [rbp - 0x1d8], rsi
    *(uint8_t*)0x7fff001fec5f = t672;
    *(uint8_t*)0x7fff001fec5e = t673;
    *(uint8_t*)0x7fff001fec5d = t674;
    *(uint8_t*)0x7fff001fec5c = t675;
    *(uint8_t*)0x7fff001fec5b = t676;
    *(uint8_t*)0x7fff001fec5a = t677;
    *(uint8_t*)0x7fff001fec59 = t678;
    *(uint64_t*)0x7fff001fec58 = v17558;

    // 0x14184aa61: mov edi, r8d
    *(bytes<0>*)<sym> = t679;

    // 0x14184aa69: and edi, eax
    *(bytes<0>*)<sym> = t680;

    // 0x14184aa98: add edx, ecx
    *(bytes<0>*)<sym> = t681;

    // 0x14184aa9a: lea ecx, [rax + r8]
    *(bytes<0>*)<sym> = t682;

    // 0x14184aaa3: and ecx, esi
    *(bytes<0>*)<sym> = t683;

    // 0x14184aaa8: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t684;
    *(uint8_t*)0x7fff001fecd6 = t685;
    *(uint8_t*)0x7fff001fecd5 = t686;
    *(uint8_t*)0x7fff001fecd4 = t687;
    *(uint8_t*)0x7fff001fecd3 = t688;
    *(uint8_t*)0x7fff001fecd2 = t689;
    *(uint8_t*)0x7fff001fecd1 = t690;
    *(uint64_t*)0x7fff001fecd0 = v17650;

    // 0x14184aaaf: lea ecx, [rax + r8]
    *(bytes<0>*)<sym> = t682;

    // 0x14184aab3: add ecx, 0x28
    *(bytes<0>*)<sym> = t691;

    // 0x14184aab6: and ecx, esi
    *(bytes<0>*)<sym> = t692;

    // 0x14184aabf: mov ebx, r15d
    *(bytes<0>*)<sym> = t693;

    // 0x14184aac2: and ebx, esi
    *(bytes<0>*)<sym> = t694;

    // 0x14184aace: cmp edi, r10d
    *(bytes<0>*)<sym> = t695;

    // 0x14184aad5: add r9d, r12d
    *(bytes<0>*)<sym> = t696;

    // 0x14184aad8: add r15d, r9d
    *(bytes<0>*)<sym> = t697;

    // 0x14184aade: mov qword ptr [rbp - 0x158], r15
    *(uint8_t*)0x7fff001fecdf = t698;
    *(uint8_t*)0x7fff001fecde = t699;
    *(uint8_t*)0x7fff001fecdd = t700;
    *(uint8_t*)0x7fff001fecdc = t701;
    *(uint8_t*)0x7fff001fecdb = t702;
    *(uint8_t*)0x7fff001fecda = t703;
    *(uint8_t*)0x7fff001fecd9 = t704;
    *(uint64_t*)0x7fff001fecd8 = v17746;

    // 0x14184aae5: and r11d, esi
    *(bytes<0>*)<sym> = t705;

    // 0x14184aaea: cmp ecx, 0x28
    *(bytes<0>*)<sym> = t706;

    // 0x14184aaf1: lea r10d, [rdi + r15]
    *(bytes<0>*)<sym> = t707;

    // 0x14184ab06: lea edx, [r15 + rdx*4]
    *(bytes<0>*)<sym> = t708;

    // 0x14184ab11: cmp ebx, r11d
    *(bytes<0>*)<sym> = t709;

    // 0x14184ab17: test r9d, 0x7fffffff
    *(bytes<0>*)<sym> = t710;

    // 0x14184ab2b: mov dword ptr [rbp - 0x7c], r12d
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = t711;
    *(uint32_t*)0x7fff001fedb4 = t712;

    // 0x14184ab2f: test r10d, 0x7fffffff
    *(bytes<0>*)<sym> = t713;

    // 0x14184ab3f: movzx edx, dil
    *(bytes<0>*)<sym> = t714;
    *(bytes<0>*)<sym> = t715;

    // 0x14184ab9f: mov qword ptr [rbp - 0x1c8], rsi
    *(uint8_t*)0x7fff001fec6f = t716;
    *(uint8_t*)0x7fff001fec6e = t717;
    *(uint8_t*)0x7fff001fec6d = t718;
    *(uint8_t*)0x7fff001fec6c = t719;
    *(uint8_t*)0x7fff001fec6b = t720;
    *(uint8_t*)0x7fff001fec6a = t721;
    *(uint8_t*)0x7fff001fec69 = t722;
    *(uint64_t*)0x7fff001fec68 = v17997;

    // 0x14184ac06: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v18111;

    // 0x14184ad57: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v18505;

    // 0x14184aea2: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v18897;

    // 0x14184afdb: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v19291;

    // 0x14184b21f: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v19994;

    // 0x14184b6c0: mov dword ptr [rbp - 0x188], eax
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x1;
    *(uint32_t*)0x7fff001feca8 = 0x1ff;
```
