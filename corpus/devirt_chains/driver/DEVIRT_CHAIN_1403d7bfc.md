# Devirtualized pseudocode — chain driver_1403d7bfc

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d7bfc` |
| seed | `0x515b02b2f6fe3a42` |
| insns_emulated | `4000` |
| expected_insns | `5675` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1415e08f8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3681 |
| raw mem_writes | 2309 |
| stmts after lifting | 5988 |
| constant-only writes before fold | 3953 |
| constant-only writes after fold  | 3953 |
| byte-stores coalesced | 215 |
| stmts killed by DCE | 2758 |
| CSE duplicate RHS avoided | 20 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffff
   rcx = 0x0
   rdx = 0x0
   r12 = 0xd92b87cc19b49895
   r13 = 0x39930af6781f9c11
   rsp = 0x7fff001fea80
   rip = 0x1415e08fa
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3399)
    t2 = zext<?>(v3404)
    t3 = (v3412 >> 0x1a)
    t4 = concat(0x0, ((v3441 == 1) ? 0x1 : 0x0))
    t5 = zext<?>(v3449)
    t6 = (v3458 << 0x1a)
    t7 = (v3405 | v3460)
    t8 = (v3474 >> 0x34)
    t9 = concat(0x0, ((v3495 == 1) ? 0x1 : 0x0))
   t10 = zext<?>(v3499)
   t11 = zext<?>(v3507)
   t12 = (v3508 << 0x34)
   t13 = (v3467 & v3523)
   t14 = (v3525 | v3516)
   t15 = (v3554 - v3532)
   t16 = (v8309 - v3532)
   t17 = (v8311 - v8292)
   t18 = zext<?>(v8346)
   t19 = zext<?>(v8351)
   t20 = zext<?>(v8366)
   t21 = zext<?>(v8369)
   t22 = (v8377 >> 0x1a)
   t23 = zext<?>(v8388)
   t24 = zext<?>(v8402)
   t25 = concat(0x0, ((v8426 == 1) ? 0x1 : 0x0))
   t26 = zext<?>(v8434)
   t27 = (v8437 << 0x1a)
   t28 = (v8370 | v8439)
   t29 = (v8453 >> 0x34)
   t30 = concat(0x0, ((v8487 == 1) ? 0x1 : 0x0))
   t31 = zext<?>(v8491)
   t32 = zext<?>(v8499)
   t33 = (v8500 << 0x34)
   t34 = (v8446 & v8515)
   t35 = (v8517 - v8524)
   t36 = (v8526 + v8508)
   t37 = (v8771 - v8744)
   t38 = (v8744 + v8750)
   t39 = (v9052 + v9050)
   t40 = zext<?>(v10329)
   t41 = zext<?>(v10340)
   t42 = zext<?>(v10358)
   t43 = (v10359 << 0x1a)
   t44 = (v10341 | v10369)
   t45 = zext<?>(v10383)
   t46 = concat(extract<63:16>(v10399), (extract<15:0>(v10399) + zext<?>(v10393)))
   t47 = zext<?>(v10410)
   t48 = (v10411 << 0x34)
   t49 = (v10376 & v10420)
   t50 = (v10422 - v10429)
   t51 = (v10431 + v10413)
   t52 = (v10453 - v10449)
   t53 = (v10449 + v10429)
   t54 = zext<?>(v11209)
   t55 = zext<?>(v11212)
   t56 = zext<?>(v11223)
   t57 = zext<?>(v11242)
   t58 = zext<?>(v11261)
   t59 = zext<?>(v11270)
   t60 = concat(0x0, (((~(v11287) & ~(v11291)) == 1) ? 0x1 : 0x0))
   t61 = zext<?>(v11295)
   t62 = zext<?>(v11314)
   t63 = concat(0x0, (((~(v11324) & ~(v11328)) == 1) ? 0x1 : 0x0))
   t64 = concat(extract<63:8>(v11296), ((v11337 == 1) ? 0x1 : 0x0))
   t65 = concat(0x0, ((((~(v11287) & ~(v11291)) == 1) ? 0x1 : 0x0) & ((v11337 == 1) ? 0x1 : 0x0)))
   t66 = concat(0x0, (((((~(v11287) & ~(v11291)) == 1) ? 0x1 : 0x0) & ((v11337 == 1) ? 0x1 : 0x0)) | (((~(v11324) & ~(v11328)) == 1) ? 0x1 : 0x0)))
   t67 = concat(0x0, ((((((~(v11287) & ~(v11291)) == 1) ? 0x1 : 0x0) & ((v11337 == 1) ? 0x1 : 0x0)) | (((~(v11324) & ~(v11328)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v11223)))
   t68 = concat(0x0, ((v11375 == 0) ? 0x1 : 0x0))
   t69 = zext<?>(v11379)
   t70 = concat(extract<63:8>(v11380), ((v11387 == 0) ? 0x1 : 0x0))
   t71 = concat(0x0, ((v11387 == 1) ? 0x1 : 0x0))
   t72 = zext<?>(v11393)
   t73 = zext<?>(v11401)
   t74 = concat(0x0, (((v11375 == 0) ? 0x1 : 0x0) & ((v11387 == 1) ? 0x1 : 0x0)))
   t75 = concat(0x0, ((((v11375 == 0) ? 0x1 : 0x0) & ((v11387 == 1) ? 0x1 : 0x0)) | ((v11387 == 0) ? 0x1 : 0x0)))
   t76 = concat(0x0, (((((v11375 == 0) ? 0x1 : 0x0) & ((v11387 == 1) ? 0x1 : 0x0)) | ((v11387 == 0) ? 0x1 : 0x0)) + ((((((~(v11287) & ~(v11291)) == 1) ? 0x1 : 0x0) & ((v11337 == 1) ? 0x1 : 0x0)) | (((~(v11324) & ~(v11328)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v11223))))
   t77 = zext<?>(v11432)
   t78 = zext<?>(v11435)
   t79 = zext<?>(v11443)
   t80 = zext<?>(v11451)
   t81 = concat(0x0, ((((((v11375 == 0) ? 0x1 : 0x0) & ((v11387 == 1) ? 0x1 : 0x0)) | ((v11387 == 0) ? 0x1 : 0x0)) + ((((((~(v11287) & ~(v11291)) == 1) ? 0x1 : 0x0) & ((v11337 == 1) ? 0x1 : 0x0)) | (((~(v11324) & ~(v11328)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v11223))) - 0x1))
   t82 = concat(0x0, (((((((v11375 == 0) ? 0x1 : 0x0) & ((v11387 == 1) ? 0x1 : 0x0)) | ((v11387 == 0) ? 0x1 : 0x0)) + ((((((~(v11287) & ~(v11291)) == 1) ? 0x1 : 0x0) & ((v11337 == 1) ? 0x1 : 0x0)) | (((~(v11324) & ~(v11328)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v11223))) - 0x1) & 0x2))
   t83 = concat(0x0, ((((((((v11375 == 0) ? 0x1 : 0x0) & ((v11387 == 1) ? 0x1 : 0x0)) | ((v11387 == 0) ? 0x1 : 0x0)) + ((((((~(v11287) & ~(v11291)) == 1) ? 0x1 : 0x0) & ((v11337 == 1) ? 0x1 : 0x0)) | (((~(v11324) & ~(v11328)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v11223))) - 0x1) & 0x2) >> 0x1))
   t84 = zext<?>(v11489)
   t85 = zext<?>(v11498)
   t86 = zext<?>(v11520)
   t87 = (v11530 ^ v11528)
   t88 = (v11532 * v11528)
   t89 = (v11543 >> 0x3c)
   t90 = (v11552 >> 0x20)
   t91 = (v11554 >> (zext<64>(extract<7:0>(v11545)) & 0x3f))
   t92 = concat(extract<63:8>(v11568), (extract<7:0>(v11520) & ((((((((v11375 == 0) ? 0x1 : 0x0) & ((v11387 == 1) ? 0x1 : 0x0)) | ((v11387 == 0) ? 0x1 : 0x0)) + ((((((~(v11287) & ~(v11291)) == 1) ? 0x1 : 0x0) & ((v11337 == 1) ? 0x1 : 0x0)) | (((~(v11324) & ~(v11328)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v11223))) - 0x1) & 0x2) >> 0x1)))
   t93 = concat(extract<63:8>(v11568), ((extract<7:0>(v11520) & ((((((((v11375 == 0) ? 0x1 : 0x0) & ((v11387 == 1) ? 0x1 : 0x0)) | ((v11387 == 0) ? 0x1 : 0x0)) + ((((((~(v11287) & ~(v11291)) == 1) ? 0x1 : 0x0) & ((v11337 == 1) ? 0x1 : 0x0)) | (((~(v11324) & ~(v11328)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v11223))) - 0x1) & 0x2) >> 0x1)) ^ ((((((((v11375 == 0) ? 0x1 : 0x0) & ((v11387 == 1) ? 0x1 : 0x0)) | ((v11387 == 0) ? 0x1 : 0x0)) + ((((((~(v11287) & ~(v11291)) == 1) ? 0x1 : 0x0) & ((v11337 == 1) ? 0x1 : 0x0)) | (((~(v11324) & ~(v11328)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v11223))) - 0x1) & 0x2) >> 0x1)))
   t94 = (v11561 ^ v11539)
   t95 = (v11584 * v11528)
   t96 = (v11597 ^ v11595)
   t97 = (v11599 * v11595)
   t98 = (v11610 >> 0x3c)
   t99 = (v11619 >> 0x20)
  t100 = (v11621 >> (zext<64>(extract<7:0>(v11612)) & 0x3f))
  t101 = (v11628 ^ v11606)
  t102 = (v11635 * v11595)
  t103 = (v11591 ^ v11642)
  t104 = (v11655 ^ v11653)
  t105 = (v11657 * v11653)
  t106 = (v11668 >> 0x3c)
  t107 = (v11677 >> 0x20)
  t108 = (v11679 >> (zext<64>(extract<7:0>(v11670)) & 0x3f))
  t109 = (v11693 ^ v11646)
  t110 = (v11686 ^ v11664)
  t111 = (v11702 * v11653)
  t112 = (v11709 ^ v11642)
  t113 = (v11452 ^ v11720)
  t114 = (v11722 * v11720)
  t115 = (v11733 >> 0x3c)
  t116 = (v11742 >> 0x20)
  t117 = (v11744 >> (zext<64>(extract<7:0>(v11735)) & 0x3f))
  t118 = (v11758 ^ v11713)
  t119 = (v11760 | v11695)
  t120 = (v11751 ^ v11729)
  t121 = (v11774 * v11720)
  t122 = (v11781 ^ v11642)
  t123 = (v11792 ^ v11785)
  t124 = (v11794 | v11767)
  t125 = concat(extract<63:8>(v11801), ((v11806 == 0) ? 0x1 : 0x0))
  t126 = concat(extract<63:8>(v11568), ~(((extract<7:0>(v11520) & ((((((((v11375 == 0) ? 0x1 : 0x0) & ((v11387 == 1) ? 0x1 : 0x0)) | ((v11387 == 0) ? 0x1 : 0x0)) + ((((((~(v11287) & ~(v11291)) == 1) ? 0x1 : 0x0) & ((v11337 == 1) ? 0x1 : 0x0)) | (((~(v11324) & ~(v11328)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v11223))) - 0x1) & 0x2) >> 0x1)) ^ ((((((((v11375 == 0) ? 0x1 : 0x0) & ((v11387 == 1) ? 0x1 : 0x0)) | ((v11387 == 0) ? 0x1 : 0x0)) + ((((((~(v11287) & ~(v11291)) == 1) ? 0x1 : 0x0) & ((v11337 == 1) ? 0x1 : 0x0)) | (((~(v11324) & ~(v11328)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v11223))) - 0x1) & 0x2) >> 0x1))))
  t127 = concat(extract<63:8>(v11801), (((v11806 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v11520) & ((((((((v11375 == 0) ? 0x1 : 0x0) & ((v11387 == 1) ? 0x1 : 0x0)) | ((v11387 == 0) ? 0x1 : 0x0)) + ((((((~(v11287) & ~(v11291)) == 1) ? 0x1 : 0x0) & ((v11337 == 1) ? 0x1 : 0x0)) | (((~(v11324) & ~(v11328)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v11223))) - 0x1) & 0x2) >> 0x1)) ^ ((((((((v11375 == 0) ? 0x1 : 0x0) & ((v11387 == 1) ? 0x1 : 0x0)) | ((v11387 == 0) ? 0x1 : 0x0)) + ((((((~(v11287) & ~(v11291)) == 1) ? 0x1 : 0x0) & ((v11337 == 1) ? 0x1 : 0x0)) | (((~(v11324) & ~(v11328)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v11223))) - 0x1) & 0x2) >> 0x1)))))
  t128 = concat(extract<63:8>(v11521), (extract<7:0>(v11520) & (((v11806 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v11520) & ((((((((v11375 == 0) ? 0x1 : 0x0) & ((v11387 == 1) ? 0x1 : 0x0)) | ((v11387 == 0) ? 0x1 : 0x0)) + ((((((~(v11287) & ~(v11291)) == 1) ? 0x1 : 0x0) & ((v11337 == 1) ? 0x1 : 0x0)) | (((~(v11324) & ~(v11328)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v11223))) - 0x1) & 0x2) >> 0x1)) ^ ((((((((v11375 == 0) ? 0x1 : 0x0) & ((v11387 == 1) ? 0x1 : 0x0)) | ((v11387 == 0) ? 0x1 : 0x0)) + ((((((~(v11287) & ~(v11291)) == 1) ? 0x1 : 0x0) & ((v11337 == 1) ? 0x1 : 0x0)) | (((~(v11324) & ~(v11328)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v11223))) - 0x1) & 0x2) >> 0x1))))))
  t129 = zext<?>(v12147)
  t130 = (v12163 * v12161)
  t131 = (v12173 * v12148)
  t132 = (v12181 + v12175)
  t133 = concat(extract<63:8>(v11521), 0x0)
  t134 = (v12469 ^ v12465)
  t135 = (v12471 * v12465)
  t136 = (v12482 >> 0x3c)
  t137 = (v12491 >> 0x20)
  t138 = (v12493 >> (zext<64>(extract<7:0>(v12484)) & 0x3f))
  t139 = (v12500 ^ v12478)
  t140 = (v12531 * v12465)
  t141 = (v12544 ^ v12542)
  t142 = (v12546 * v12542)
  t143 = (v12557 >> 0x3c)
  t144 = (v12566 >> 0x20)
  t145 = (v12568 >> (zext<64>(extract<7:0>(v12559)) & 0x3f))
  t146 = (v12575 ^ v12553)
  t147 = (v12582 * v12542)
  t148 = (v12175 - v12201)
  t149 = (v12623 + v12613)
  t150 = (v12673 + v12665)
  t151 = (v12589 ^ v12538)
  t152 = concat(0x0, ((v12728 == 1) ? 0x1 : 0x0))
  t153 = (v12738 ^ v12736)
  t154 = (v12740 * v12736)
  t155 = (v12751 >> 0x3c)
  t156 = (v12760 >> 0x20)
  t157 = (v12762 >> (zext<64>(extract<7:0>(v12753)) & 0x3f))
  t158 = (v12769 ^ v12747)
  t159 = (v12776 * v12736)
  t160 = (v12783 ^ v12538)
  t161 = concat(0x0, ((v12809 == 1) ? 0x1 : 0x0))
  t162 = (v12828 ^ v12826)
  t163 = (v12830 * v12826)
  t164 = (v12841 >> 0x3c)
  t165 = (v12850 >> 0x20)
  t166 = (v12852 >> (zext<64>(extract<7:0>(v12843)) & 0x3f))
  t167 = (v12859 ^ v12837)
  t168 = (v12866 * v12826)
  t169 = zext<?>(v12877)
  t170 = concat(extract<63:8>(v12878), (((v12728 == 1) ? 0x1 : 0x0) & ((v12809 == 1) ? 0x1 : 0x0)))
  t171 = concat(extract<63:8>(v12878), ((((v12728 == 1) ? 0x1 : 0x0) & ((v12809 == 1) ? 0x1 : 0x0)) & 0x1))
  t172 = (v12873 ^ v12538)
  t173 = concat(0x0, ((v12916 == 1) ? 0x1 : 0x0))
  t174 = (v12929 ^ v12927)
  t175 = (v12931 * v12927)
  t176 = (v12942 >> 0x3c)
  t177 = (v12951 >> 0x20)
  t178 = (v12953 >> (zext<64>(extract<7:0>(v12944)) & 0x3f))
  t179 = (v12960 ^ v12938)
  t180 = (v12967 * v12927)
  t181 = (v12974 ^ v12538)
  t182 = (v12978 + v12665)
  t183 = (v12985 - v12700)
  t184 = (v13001 + v12993)
  t185 = zext<?>(v13254)
  t186 = zext<?>(v13257)
  t187 = (v13003 * v13258)
  t188 = (v13306 + v13276)
  t189 = (v13321 - v13308)
  t190 = (v13323 + v13331)
  t191 = (v12665 + v13104)
  t192 = (v13378 - v13306)
  t193 = (v13380 - v13276)
  t194 = (v13388 - v13354)
  t195 = (v13396 + v13404)
  t196 = (v12665 + v13173)
  t197 = (v13440 - v13306)
  t198 = (v13442 - v13276)
  t199 = (v13450 - v13354)
  t200 = (v13458 - v13414)
  t201 = (v13466 + v13474)
  t202 = (v12665 + v13762)
  t203 = (v13780 - v12696)
  t204 = (v13788 - v13276)
  t205 = (v13796 - v13354)
  t206 = (v13804 - v13414)
  t207 = (v13812 - v13484)
  t208 = (v13828 + v13820)
  t209 = (v12165 + v2792)
  t210 = (v13838 + v12197)
  t211 = (v13854 + v13308)
  t212 = (v13862 + v13354)
  t213 = (v13870 + v13414)
  t214 = (v13878 + v13484)
  t215 = (v13894 + v13886)
  t216 = (v14024 + v13948)
  t217 = (v13948 + v3025)
  t218 = (v14077 | v12683)
  t219 = (v14061 * v14079)
  t220 = (v14045 + v14097)
  t221 = (v14069 - v14097)
  t222 = (v14166 + v14101)
  t223 = (v15534 * v15536)
  t224 = extract<127:64>((0xb62c05ddffffffff * zext<?>(v15536)))
  t225 = (v15547 * v15536)
  t226 = (v15545 | v15549)
  t227 = (v15562 * v15560)
  t228 = (v15568 * v15543)
  t229 = (v15574 * v15560)
  t230 = extract<127:64>((zext<?>(v15574) * 0x1c758efc26c50faa))
  t231 = (v15577 + v15570)
  t232 = (v15581 + v15564)
  t233 = (v15576 + v15502)
  t234 = ((v15589 + v15526) + zext<?>(v15599))
  t235 = (v15553 * v15674)
  t236 = (v15680 * v15674)
  t237 = extract<127:64>((zext<?>(v15680) * 0xe38a7103d93af056))
  t238 = (v15691 * v15543)
  t239 = (v15689 + v15693)
  t240 = (v15697 + v15676)
  t241 = (v15644 + v15687)
  t242 = ((v15672 + v15705) + zext<?>(v15715))
  t243 = (v15687 - v15848)
  t244 = (v15705 - (v15833 + zext<?>(v15879)))
  t245 = (v15799 + v15877)
  t246 = ((v15869 + v15885) + zext<?>(v15895))
  t247 = zext<?>(v15920)
  t248 = concat(extract<63:8>(v15921), (((v12916 == 1) ? 0x1 : 0x0) & ((v12728 == 1) ? 0x1 : 0x0)))
  t249 = concat(extract<63:8>(v15921), ((((v12916 == 1) ? 0x1 : 0x0) & ((v12728 == 1) ? 0x1 : 0x0)) & 0x1))
  t250 = zext<?>(v15940)
  t251 = zext<?>(v15945)
  t252 = zext<?>(v15964)
  t253 = (v16061 + zext<?>(v16055))
  t254 = (v16053 + v15985)
  t255 = ((v16065 + v16006) + zext<?>(v16075))
  t256 = (v16081 - zext<?>(v16091))
  t257 = (v16153 * v15965)
  t258 = (v16170 * v15965)
  t259 = -(v16176)
  t260 = -((v16166 + zext<?>(v16191)))
  t261 = (v15885 + zext<?>(v16220))
  t262 = (v16218 + v15980)
  t263 = ((v16226 + v16006) + zext<?>(v16236))
  t264 = (v16242 - zext<?>(v16252))
  t265 = (v16250 - v16172)
  t266 = (v16258 - (v16166 + zext<?>(v16268)))
  t267 = (v15885 + zext<?>(v16403))
  t268 = (v16401 + v15980)
  t269 = ((v16409 + v16006) + zext<?>(v16419))
  t270 = (v16425 - zext<?>(v16437))
  t271 = (v16435 - v16172)
  t272 = (v16443 - (v16459 + zext<?>(v16453)))
  t273 = (v16451 - v16397)
  t274 = (v16461 - (v16393 + zext<?>(v16471)))
  t275 = (v16189 - v16397)
  t276 = (v16199 - (v16393 + zext<?>(v16524)))
  t277 = (v16522 + v16089)
  t278 = ((v16530 + v16110) + zext<?>(v16540))
  t279 = (v16538 - v16518)
  t280 = (v16546 - (v16514 + zext<?>(v16556)))
  t281 = (v15616 + zext<?>(v16593))
  t282 = (v16591 + v15848)
  t283 = ((v16599 + v15833) + zext<?>(v16609))
  t284 = (v16607 + v16172)
  t285 = ((v16615 + v16459) + zext<?>(v16625))
  t286 = (v16623 + v16397)
  t287 = ((v16631 + v16393) + zext<?>(v16641))
  t288 = (v16639 + v16518)
  t289 = ((v16647 + v16514) + zext<?>(v16657))
  t290 = (v16663 + zext<?>(v16683))
  t291 = concat(extract<63:8>(v16721), (v12146 ^ 0x1))
  t292 = (v16732 | v16739)
  t293 = zext<?>(v16749)
  t294 = (v16741 | v16750)
  t295 = (v16769 * v16763)
  t296 = (v16790 * v16788)
  t297 = (v16792 + v16765)
  t298 = (v16784 * v16759)
  t299 = (v16826 + v16804)
  t300 = (v16836 + v16804)
  t301 = (v16796 + v16858)
  t302 = (v16848 - v16858)
  t303 = (v16880 + v16862)
  t304 = zext<?>(v16905)
  t305 = zext<?>(v16910)
  t306 = zext<?>(v16928)
  t307 = zext<?>(v16937)
  t308 = (v16929 << 0x1a)
  t309 = (v16911 | v16945)
  t310 = concat(extract<63:16>(v16967), (extract<15:0>(v16967) + zext<?>(v16961)))
  t311 = (v16952 & v16977)
  t312 = zext<?>(v16987)
  t313 = (v16988 << 0x34)
  t314 = (v16979 | v16990)
  t315 = (v17040 * v16997)
  t316 = (v16997 * v17046)
  t317 = (v16903 + v17042)
  t318 = (v17060 * v17052)
  t319 = (v17048 + v17062)
  t320 = (v17121 + v17042)
  t321 = (v17125 - v17062)
  t322 = (v17141 - v17062)
  t323 = (v17066 + v17151)
  t324 = (v17143 - v17151)
  t325 = (v17173 + v17157)
  t326 = (v17676 * v17678)
  t327 = -(v17680)
  t328 = (v17692 - v17720)
  t329 = (v17700 - v17720)
  t330 = (v17710 + v17720)
  t331 = (v17732 - v17750)
  t332 = (v17740 + v17750)
  t333 = (v17795 * v17797)
  t334 = (v17805 * v17803)
  t335 = (v17813 * v17797)
  t336 = (v17807 * v17824)
  t337 = (v17830 * v17799)
  t338 = (v17832 + v17826)
  t339 = (v17844 * v17799)
  t340 = (v17809 + v17846)
  t341 = (v17850 + v17858)
  t342 = (v17846 - v17862)
  t343 = (v17866 + v17820)
  t344 = (v17860 - v17862)
  t345 = (v17678 * v17894)
  t346 = (v17904 + v17850)
  t347 = (v17923 - v17862)
  t348 = (v17931 - v17911)
  t349 = (v17947 + v17939)
  t350 = (v17957 * v17824)
  t351 = (v17959 + v17850)
  t352 = (v17975 - v17862)
  t353 = (v17983 - v17911)
  t354 = (v17991 - v17971)
  t355 = (v17971 + v17911)
  t356 = (v17862 + v17836)
  t357 = (v17894 - v18007)
  t358 = (v18023 + v18007)
  t359 = (v18031 - v18047)
  t360 = (v18039 + v18047)
  t361 = concat(extract<63:8>(v17836), 0x0)
  t362 = (v18184 * v18186)
  t363 = (v18192 * v18186)
  t364 = (v18200 * v18198)
  t365 = (v18202 + v18188)
  t366 = (v18194 * v18182)
  t367 = (v18218 - v2880)
  t368 = (v18228 * v18220)
  t369 = (v18234 + v18230)
  t370 = (v18244 * v18198)
  t371 = (v18236 + v18214)
  t372 = (v18246 + v18214)
  t373 = (v18206 + v18266)
  t374 = (v18258 - v18266)
  t375 = (v18286 + v18270)
  t376 = extract<63:56>(v2048)
  t377 = extract<55:48>(v2048)
  t378 = extract<47:40>(v2048)
  t379 = extract<39:32>(v2048)
  t380 = extract<31:24>(v2048)
  t381 = extract<23:16>(v2048)
  t382 = extract<15:8>(v2048)
  t383 = extract<63:56>(v2050)
  t384 = extract<55:48>(v2050)
  t385 = extract<47:40>(v2050)
  t386 = extract<39:32>(v2050)
  t387 = extract<31:24>(v2050)
  t388 = extract<23:16>(v2050)
  t389 = extract<15:8>(v2050)
  t390 = extract<63:56>(v2054)
  t391 = extract<55:48>(v2054)
  t392 = extract<47:40>(v2054)
  t393 = extract<39:32>(v2054)
  t394 = extract<31:24>(v2054)
  t395 = extract<23:16>(v2054)
  t396 = extract<15:8>(v2054)
  t397 = extract<63:56>(v2058)
  t398 = extract<55:48>(v2058)
  t399 = extract<47:40>(v2058)
  t400 = extract<39:32>(v2058)
  t401 = extract<31:24>(v2058)
  t402 = extract<23:16>(v2058)
  t403 = extract<15:8>(v2058)
  t404 = extract<63:56>(v2056)
  t405 = extract<55:48>(v2056)
  t406 = extract<47:40>(v2056)
  t407 = extract<39:32>(v2056)
  t408 = extract<31:24>(v2056)
  t409 = extract<23:16>(v2056)
  t410 = extract<15:8>(v2056)
  t411 = extract<63:56>(v2051)
  t412 = extract<55:48>(v2051)
  t413 = extract<47:40>(v2051)
  t414 = extract<39:32>(v2051)
  t415 = extract<31:24>(v2051)
  t416 = extract<23:16>(v2051)
  t417 = extract<15:8>(v2051)
  t418 = extract<63:56>(v2053)
  t419 = extract<55:48>(v2053)
  t420 = extract<47:40>(v2053)
  t421 = extract<39:32>(v2053)
  t422 = extract<31:24>(v2053)
  t423 = extract<23:16>(v2053)
  t424 = extract<15:8>(v2053)
  t425 = extract<63:56>(v2055)
  t426 = extract<55:48>(v2055)
  t427 = extract<47:40>(v2055)
  t428 = extract<39:32>(v2055)
  t429 = extract<31:24>(v2055)
  t430 = extract<23:16>(v2055)
  t431 = extract<15:8>(v2055)
  t432 = extract<63:56>(v2057)
  t433 = extract<55:48>(v2057)
  t434 = extract<47:40>(v2057)
  t435 = extract<39:32>(v2057)
  t436 = extract<31:24>(v2057)
  t437 = extract<23:16>(v2057)
  t438 = extract<15:8>(v2057)
  t439 = extract<63:56>(v2403)
  t440 = extract<55:48>(v2403)
  t441 = extract<47:40>(v2403)
  t442 = extract<39:32>(v2403)
  t443 = extract<31:24>(v2403)
  t444 = extract<23:16>(v2403)
  t445 = extract<15:8>(v2403)
  t446 = extract<63:56>(v2059)
  t447 = extract<55:48>(v2059)
  t448 = extract<47:40>(v2059)
  t449 = extract<39:32>(v2059)
  t450 = extract<31:24>(v2059)
  t451 = extract<23:16>(v2059)
  t452 = extract<15:8>(v2059)
  t453 = extract<63:56>(v2049)
  t454 = extract<55:48>(v2049)
  t455 = extract<47:40>(v2049)
  t456 = extract<39:32>(v2049)
  t457 = extract<31:24>(v2049)
  t458 = extract<23:16>(v2049)
  t459 = extract<15:8>(v2049)
  t460 = extract<63:56>(v2805)
  t461 = extract<55:48>(v2805)
  t462 = extract<47:40>(v2805)
  t463 = extract<39:32>(v2805)
  t464 = extract<31:24>(v2805)
  t465 = extract<23:16>(v2805)
  t466 = extract<15:8>(v2805)
  t467 = extract<63:56>(v3025)
  t468 = extract<55:48>(v3025)
  t469 = extract<47:40>(v3025)
  t470 = extract<39:32>(v3025)
  t471 = extract<31:24>(v3025)
  t472 = extract<23:16>(v3025)
  t473 = extract<15:8>(v3025)
  t474 = extract<63:56>(v3116)
  t475 = extract<55:48>(v3116)
  t476 = extract<47:40>(v3116)
  t477 = extract<39:32>(v3116)
  t478 = extract<31:24>(v3116)
  t479 = extract<23:16>(v3116)
  t480 = extract<15:8>(v3116)
  t481 = extract<63:56>(v3131)
  t482 = extract<55:48>(v3131)
  t483 = extract<47:40>(v3131)
  t484 = extract<39:32>(v3131)
  t485 = extract<31:24>(v3131)
  t486 = extract<23:16>(v3131)
  t487 = extract<15:8>(v3131)
  t488 = extract<63:56>(v3144)
  t489 = extract<55:48>(v3144)
  t490 = extract<47:40>(v3144)
  t491 = extract<39:32>(v3144)
  t492 = extract<31:24>(v3144)
  t493 = extract<23:16>(v3144)
  t494 = extract<15:8>(v3144)
  t495 = extract<31:0>((0x6 + v3129))
  t496 = (v3399 & 0x3ffffff)
  t497 = extract<63:56>(v3129)
  t498 = extract<55:48>(v3129)
  t499 = extract<47:40>(v3129)
  t500 = extract<39:32>(v3129)
  t501 = extract<31:24>(v3129)
  t502 = extract<23:16>(v3129)
  t503 = extract<15:8>(v3129)
  t504 = (v3404 - 0x6)
  t505 = (extract<31:0>(v3425) + extract<31:0>(v3447))
  t506 = (v3449 & 0x3ffffff)
  t507 = (extract<31:0>(v3497) & extract<31:0>(v3447))
  t508 = (v3499 + extract<31:0>(v3476))
  t509 = extract<63:56>(v3532)
  t510 = extract<55:48>(v3532)
  t511 = extract<47:40>(v3532)
  t512 = extract<39:32>(v3532)
  t513 = extract<31:24>(v3532)
  t514 = extract<23:16>(v3532)
  t515 = extract<15:8>(v3532)
  t516 = extract<63:56>(v3556)
  t517 = extract<55:48>(v3556)
  t518 = extract<47:40>(v3556)
  t519 = extract<39:32>(v3556)
  t520 = extract<31:24>(v3556)
  t521 = extract<23:16>(v3556)
  t522 = extract<15:8>(v3556)
  t523 = extract<63:56>(v8292)
  t524 = extract<55:48>(v8292)
  t525 = extract<47:40>(v8292)
  t526 = extract<39:32>(v8292)
  t527 = extract<31:24>(v8292)
  t528 = extract<23:16>(v8292)
  t529 = extract<15:8>(v8292)
  t530 = extract<63:56>(v8329)
  t531 = extract<55:48>(v8329)
  t532 = extract<47:40>(v8329)
  t533 = extract<39:32>(v8329)
  t534 = extract<31:24>(v8329)
  t535 = extract<23:16>(v8329)
  t536 = extract<15:8>(v8329)
  t537 = extract<31:0>(v8344)
  t538 = (v8346 & 0x3ffffff)
  t539 = extract<31:24>(v8351)
  t540 = extract<23:16>(v8351)
  t541 = extract<15:8>(v8351)
  t542 = extract<31:0>((0xc + v8344))
  t543 = (v8366 & 0x3ffffff)
  t544 = extract<31:0>(v8381)
  t545 = extract<63:56>(v8381)
  t546 = extract<55:48>(v8381)
  t547 = extract<47:40>(v8381)
  t548 = extract<39:32>(v8381)
  t549 = extract<31:24>(v8381)
  t550 = extract<23:16>(v8381)
  t551 = extract<15:8>(v8381)
  t552 = (v8388 & 0x3ffffff)
  t553 = extract<31:24>(v8402)
  t554 = extract<23:16>(v8402)
  t555 = extract<15:8>(v8402)
  t556 = (v8369 - 0xc)
  t557 = extract<31:0>((v8432 + v8381))
  t558 = extract<63:56>(v8455)
  t559 = extract<55:48>(v8455)
  t560 = extract<47:40>(v8455)
  t561 = extract<39:32>(v8455)
  t562 = extract<31:24>(v8455)
  t563 = extract<23:16>(v8455)
  t564 = extract<15:8>(v8455)
  t565 = (v8434 & 0x3ffffff)
  t566 = (extract<31:0>(v8489) & extract<31:0>(v8432))
  t567 = (v8491 + extract<31:0>(v8462))
  t568 = (extract<31:0>(v10327) + 0x8)
  t569 = (v10329 & 0x3ffffff)
  t570 = (v10340 - v8351)
  t571 = (extract<31:0>(v10356) + zext<?>(v10350))
  t572 = (v10358 & 0x3ffffff)
  t573 = (v10383 - v8402)
  t574 = (extract<15:0>(v10399) + zext<?>(v10393))
  t575 = zext<?>(v10409)
  t576 = extract<31:0>(v11207)
  t577 = -(v11209)
  t578 = (v11212 >> 0x1e)
  t579 = (v11212 >> 0xf)
  t580 = -(extract<31:0>(v11207))
  t581 = (v11261 & 0x7fff)
  t582 = -(extract<15:0>(v11270))
  t583 = (v11242 + extract<31:0>(v11293))
  t584 = (0x7fff & v11295)
  t585 = -(extract<15:0>(v11314))
  t586 = (v11295 & 0x7fff)
  t587 = extract<31:0>((v11377 + v11306))
  t588 = (v11379 & 0x7fff)
  t589 = (v11295 << 0xf)
  t590 = (v11393 | v11270)
  t591 = ((((((~(v11287) & ~(v11291)) == 1) ? 0x1 : 0x0) & ((v11337 == 1) ? 0x1 : 0x0)) | (((~(v11324) & ~(v11328)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v11223))
  t592 = zext<?>(v11431)
  t593 = (v11432 << 0x1e)
  t594 = (v11401 & 0x3fffffff)
  t595 = (v11443 | v11435)
  t596 = (0xb2d35a22 + extract<31:0>(v11207))
  t597 = (v11489 + 0x778a3fd)
  t598 = extract<63:56>(v11499)
  t599 = extract<55:48>(v11499)
  t600 = extract<47:40>(v11499)
  t601 = extract<39:32>(v11499)
  t602 = extract<31:24>(v11498)
  t603 = extract<23:16>(v11498)
  t604 = extract<15:8>(v11498)
  t605 = (v11498 >> 0x1f)
  t606 = zext<?>(v12146)
  t607 = extract<63:56>(v12148)
  t608 = extract<55:48>(v12148)
  t609 = extract<47:40>(v12148)
  t610 = extract<39:32>(v12148)
  t611 = extract<31:24>(v12147)
  t612 = extract<23:16>(v12147)
  t613 = extract<15:8>(v12147)
  t614 = extract<63:56>(v12197)
  t615 = extract<55:48>(v12197)
  t616 = extract<47:40>(v12197)
  t617 = extract<39:32>(v12197)
  t618 = extract<31:24>(v12197)
  t619 = extract<23:16>(v12197)
  t620 = extract<15:8>(v12197)
  t621 = extract<63:56>(v12696)
  t622 = extract<55:48>(v12696)
  t623 = extract<47:40>(v12696)
  t624 = extract<39:32>(v12696)
  t625 = extract<31:24>(v12696)
  t626 = extract<23:16>(v12696)
  t627 = extract<15:8>(v12696)
  t628 = (v12713 - v12720)
  t629 = ((v12728 == 1) ? 0x1 : 0x0)
  t630 = (v12787 - v12794)
  t631 = extract<31:0>(v12730)
  t632 = (v12894 - v12901)
  t633 = ((v12916 == 1) ? 0x1 : 0x0)
  t634 = extract<31:0>(v12918)
  t635 = ((((v12728 == 1) ? 0x1 : 0x0) & ((v12809 == 1) ? 0x1 : 0x0)) & 0x1)
  t636 = zext<?>(v13253)
  t637 = (v13254 & extract<31:0>(v12918))
  t638 = extract<63:56>(v13258)
  t639 = extract<55:48>(v13258)
  t640 = extract<47:40>(v13258)
  t641 = extract<39:32>(v13258)
  t642 = extract<31:24>(v13257)
  t643 = extract<23:16>(v13257)
  t644 = extract<15:8>(v13257)
  t645 = extract<63:56>(v13308)
  t646 = extract<55:48>(v13308)
  t647 = extract<47:40>(v13308)
  t648 = extract<39:32>(v13308)
  t649 = extract<31:24>(v13308)
  t650 = extract<23:16>(v13308)
  t651 = extract<15:8>(v13308)
  t652 = extract<63:56>(v13919)
  t653 = extract<55:48>(v13919)
  t654 = extract<47:40>(v13919)
  t655 = extract<39:32>(v13919)
  t656 = extract<31:24>(v13919)
  t657 = extract<23:16>(v13919)
  t658 = extract<15:8>(v13919)
  t659 = extract<63:56>(v14079)
  t660 = extract<55:48>(v14079)
  t661 = extract<47:40>(v14079)
  t662 = extract<39:32>(v14079)
  t663 = extract<31:24>(v14079)
  t664 = extract<23:16>(v14079)
  t665 = extract<15:8>(v14079)
  t666 = extract<63:56>(v14267)
  t667 = extract<55:48>(v14267)
  t668 = extract<47:40>(v14267)
  t669 = extract<39:32>(v14267)
  t670 = extract<31:24>(v14267)
  t671 = extract<23:16>(v14267)
  t672 = extract<15:8>(v14267)
  t673 = extract<63:56>(v15597)
  t674 = extract<55:48>(v15597)
  t675 = extract<47:40>(v15597)
  t676 = extract<39:32>(v15597)
  t677 = extract<31:24>(v15597)
  t678 = extract<23:16>(v15597)
  t679 = extract<15:8>(v15597)
  t680 = extract<63:56>(v15616)
  t681 = extract<55:48>(v15616)
  t682 = extract<47:40>(v15616)
  t683 = extract<39:32>(v15616)
  t684 = extract<31:24>(v15616)
  t685 = extract<23:16>(v15616)
  t686 = extract<15:8>(v15616)
  t687 = extract<63:56>(v15833)
  t688 = extract<55:48>(v15833)
  t689 = extract<47:40>(v15833)
  t690 = extract<39:32>(v15833)
  t691 = extract<31:24>(v15833)
  t692 = extract<23:16>(v15833)
  t693 = extract<15:8>(v15833)
  t694 = extract<63:56>(v15848)
  t695 = extract<55:48>(v15848)
  t696 = extract<47:40>(v15848)
  t697 = extract<39:32>(v15848)
  t698 = extract<31:24>(v15848)
  t699 = extract<23:16>(v15848)
  t700 = extract<15:8>(v15848)
  t701 = extract<63:56>(v15877)
  t702 = extract<55:48>(v15877)
  t703 = extract<47:40>(v15877)
  t704 = extract<39:32>(v15877)
  t705 = extract<31:24>(v15877)
  t706 = extract<23:16>(v15877)
  t707 = extract<15:8>(v15877)
  t708 = ((((v12916 == 1) ? 0x1 : 0x0) & ((v12728 == 1) ? 0x1 : 0x0)) & 0x1)
  t709 = zext<?>(v15939)
  t710 = (extract<31:0>(v15943) & v15940)
  t711 = (v15945 | 0x1)
  t712 = extract<63:56>(v15965)
  t713 = extract<55:48>(v15965)
  t714 = extract<47:40>(v15965)
  t715 = extract<39:32>(v15965)
  t716 = extract<31:24>(v15964)
  t717 = extract<23:16>(v15964)
  t718 = extract<15:8>(v15964)
  t719 = extract<63:56>(v16172)
  t720 = extract<55:48>(v16172)
  t721 = extract<47:40>(v16172)
  t722 = extract<39:32>(v16172)
  t723 = extract<31:24>(v16172)
  t724 = extract<23:16>(v16172)
  t725 = extract<15:8>(v16172)
  t726 = extract<63:56>(v16166)
  t727 = extract<55:48>(v16166)
  t728 = extract<47:40>(v16166)
  t729 = extract<39:32>(v16166)
  t730 = extract<31:24>(v16166)
  t731 = extract<23:16>(v16166)
  t732 = extract<15:8>(v16166)
  t733 = extract<63:56>(v16681)
  t734 = extract<55:48>(v16681)
  t735 = extract<47:40>(v16681)
  t736 = extract<39:32>(v16681)
  t737 = extract<31:24>(v16681)
  t738 = extract<23:16>(v16681)
  t739 = extract<15:8>(v16681)
  t740 = extract<63:56>(v16700)
  t741 = extract<55:48>(v16700)
  t742 = extract<47:40>(v16700)
  t743 = extract<39:32>(v16700)
  t744 = extract<31:24>(v16700)
  t745 = extract<23:16>(v16700)
  t746 = extract<15:8>(v16700)
  t747 = (v12146 ^ 0x1)
  t748 = zext<?>(v16748)
  t749 = extract<63:56>(v16752)
  t750 = extract<55:48>(v16752)
  t751 = extract<47:40>(v16752)
  t752 = extract<39:32>(v16752)
  t753 = extract<31:24>(v16752)
  t754 = extract<23:16>(v16752)
  t755 = extract<15:8>(v16752)
  t756 = extract<63:56>(v16884)
  t757 = extract<55:48>(v16884)
  t758 = extract<47:40>(v16884)
  t759 = extract<39:32>(v16884)
  t760 = extract<31:24>(v16884)
  t761 = extract<23:16>(v16884)
  t762 = extract<15:8>(v16884)
  t763 = extract<31:0>((0x28 + v16903))
  t764 = (v16905 & 0x3ffffff)
  t765 = (v16910 - v8351)
  t766 = (extract<31:0>(v16926) + zext<?>(v16920))
  t767 = (0x3ffffff & v16928)
  t768 = (v16937 - v8402)
  t769 = (extract<15:0>(v16967) + zext<?>(v16961))
  t770 = zext<?>(v16986)
  t771 = extract<63:56>(v17177)
  t772 = extract<55:48>(v17177)
  t773 = extract<47:40>(v17177)
  t774 = extract<39:32>(v17177)
  t775 = extract<31:24>(v17177)
  t776 = extract<23:16>(v17177)
  t777 = extract<15:8>(v17177)
  t778 = extract<63:56>(v17776)
  t779 = extract<55:48>(v17776)
  t780 = extract<47:40>(v17776)
  t781 = extract<39:32>(v17776)
  t782 = extract<31:24>(v17776)
  t783 = extract<23:16>(v17776)
  t784 = extract<15:8>(v17776)
  t785 = extract<63:56>(v18071)
  t786 = extract<55:48>(v18071)
  t787 = extract<47:40>(v18071)
  t788 = extract<39:32>(v18071)
  t789 = extract<31:24>(v18071)
  t790 = extract<23:16>(v18071)
  t791 = extract<15:8>(v18071)
  t792 = extract<63:56>(v18163)
  t793 = extract<55:48>(v18163)
  t794 = extract<47:40>(v18163)
  t795 = extract<39:32>(v18163)
  t796 = extract<31:24>(v18163)
  t797 = extract<23:16>(v18163)
  t798 = extract<15:8>(v18163)
  t799 = extract<63:56>(v18290)
  t800 = extract<55:48>(v18290)
  t801 = extract<47:40>(v18290)
  t802 = extract<39:32>(v18290)
  t803 = extract<31:24>(v18290)
  t804 = extract<23:16>(v18290)
  t805 = extract<15:8>(v18290)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1423356ef: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1415dc973: mov rbp, rsp
    rbp = v2770;

    // 0x1415dc976: sub rsp, 0x3b0
    rsp = 0x7fff001fea80;

    // 0x1415dc97d: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1415dc988: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1415dc994: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x1415dc9cb: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x1415dc9e5: mov r8, rcx
    r8 = v2899;

    // 0x1415dc9ff: mov rdx, rax
    rdx = v2914;

    // 0x1415dca1e: imul rsi, r8
    rsi = v2934;

    // 0x1415dca22: mov r9, r8
    r9 = v2901;

    // 0x1415dca4b: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x1415dca72: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x1415dca9f: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x1415dcaae: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x1415dcabd: mov r8, qword ptr [r12 + 0x100]
    r8 = v2055;

    // 0x1415dcac5: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x1415dcad4: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x1415dcb3b: mov rdx, rax
    rdx = v2914;

    // 0x1415dcb4e: imul rsi, r9
    rsi = v3234;

    // 0x1415dcb7d: mov rdx, rax
    rdx = v2914;

    // 0x1415dcb90: imul rsi, r9
    rsi = v3309;

    // 0x1415dcbc7: imul rdx, r9
    rdx = v3367;

    // 0x1415dcbe0: lea edi, [r8 + 6]
    rdi = t1;

    // 0x1415dcbe9: and edi, eax
    rdi = t2;

    // 0x1415dcbeb: mov rax, r8
    rax = v3129;

    // 0x1415dcbf5: shr rax, 0x1a
    rax = t3;

    // 0x1415dcbfe: setb cl
    rcx = t4;

    // 0x1415dcc01: add eax, ecx
    rax = t5;

    // 0x1415dcc03: mov rdx, rax
    rdx = v3450;

    // 0x1415dcc06: shl rdx, 0x1a
    rdx = t6;

    // 0x1415dcc0a: or rdi, rdx
    rdi = t7;

    // 0x1415dcc0d: mov rdx, r8
    rdx = v3129;

    // 0x1415dcc10: shr rdx, 0x34
    rdx = t8;

    // 0x1415dcc1b: sete sil
    rsi = t9;

    // 0x1415dcc1f: and esi, ecx
    rsi = t10;

    // 0x1415dcc21: add esi, edx
    rsi = t11;

    // 0x1415dcc23: shl rsi, 0x34
    rsi = t12;

    // 0x1415dcc31: and rdi, rax
    rdi = t13;

    // 0x1415dcc34: or rdi, rsi
    rdi = t14;

    // 0x1415dcc3b: pshufd xmm2, xmm0, 0xee
    zmm2 = 0x0;

    // 0x1415dcc40: pshufd xmm3, xmm1, 0xee
    zmm3 = 0x0;

    // 0x1415dcc4c: sub rax, rdi
    rax = t15;

    // 0x1415dcd0e: mov r15, rdx
    r15 = v3895;

    // 0x1415dcd6f: mov rcx, r10
    rcx = v3595;

    // 0x1415dcd76: mov rax, r14
    rax = v3575;

    // 0x1415dcd9d: mov rcx, r10
    rcx = v3595;

    // 0x1415dcda4: mov rsi, r14
    rsi = v3575;

    // 0x1415dcdd2: mov rcx, r8
    rcx = v4123;

    // 0x1415dcde3: mov rsi, rcx
    rsi = v4251;

    // 0x1415dcde6: mov r8, rcx
    r8 = v4251;

    // 0x1415dcde9: xor rsi, rdx
    rsi = v4258;

    // 0x1415dcdf0: mov rcx, rsi
    rcx = v4271;

    // 0x1415dcdf7: mov rax, rsi
    rax = v4271;

    // 0x1415dce0e: mov r11, r8
    r11 = v4262;

    // 0x1415dce11: xor r11, rsi
    r11 = v4307;

    // 0x1415dce18: mov rcx, r11
    rcx = v4318;

    // 0x1415dce1f: mov rdi, r11
    rdi = v4318;

    // 0x1415dce61: mov rsi, r8
    rsi = v4262;

    // 0x1415dce64: xor rsi, rax
    rsi = v4398;

    // 0x1415dce6b: mov rcx, rsi
    rcx = v4420;

    // 0x1415dce72: mov r11, rsi
    r11 = v4420;

    // 0x1415dcea6: or rax, rdx
    rax = v4378;

    // 0x1415dceb3: mov rsi, r8
    rsi = v4262;

    // 0x1415dceb6: xor rsi, rdx
    rsi = v4514;

    // 0x1415dcebd: mov rcx, rsi
    rcx = v4525;

    // 0x1415dcec4: mov r11, rsi
    r11 = v4525;

    // 0x1415dcecb: shr r11, cl
    r11 = v4540;

    // 0x1415dcef3: or rcx, rax
    rcx = v4507;

    // 0x1415dcefc: mov rax, r14
    rax = v3575;

    // 0x1415dcf07: mov r11, r15
    r11 = v3899;

    // 0x1415dcf13: mov rdx, r10
    rdx = v3595;

    // 0x1415dcf21: mov rbx, r13
    rbx = v3884;

    // 0x1415dcf30: mov rdi, r14
    rdi = v3575;

    // 0x1415dcf3e: mov r12, r15
    r12 = v3899;

    // 0x1415dcf41: mov rdx, r15
    rdx = v3899;

    // 0x1415dcf48: mov r15, r13
    r15 = v3884;

    // 0x1415dcf4f: mov rcx, r10
    rcx = v3595;

    // 0x1415dcf7a: mov rbx, r14
    rbx = v3575;

    // 0x1415dcf81: mov r15, rdx
    r15 = v4736;

    // 0x1415dcf91: mov r11, r10
    r11 = v3595;

    // 0x1415dcf98: mov r8, r13
    r8 = v3884;

    // 0x1415dcfc0: mov r12, r14
    r12 = v3575;

    // 0x1415dcfc7: mov r15, rdx
    r15 = v4736;

    // 0x1415dcfce: mov rdx, r10
    rdx = v3595;

    // 0x1415dcfd5: mov r9, r13
    r9 = v3884;

    // 0x1415dd062: mov r8, r10
    r8 = v3595;

    // 0x1415dd069: mov rax, r14
    rax = v3575;

    // 0x1415dd094: mov r8, r10
    r8 = v3595;

    // 0x1415dd097: mov r12, r10
    r12 = v3595;

    // 0x1415dd09e: mov r9, r14
    r9 = v3575;

    // 0x1415dd0d6: mov r10, qword ptr [rbp - 0x28]
    r10 = v4736;

    // 0x1415dd0e3: mov rax, rcx
    rax = v5409;

    // 0x1415dd0ea: or rsi, rax
    rsi = v5413;

    // 0x1415dd157: or rsi, rax
    rsi = v5574;

    // 0x1415dd15a: mov rax, qword ptr [rbp - 0x48]
    rax = v4626;

    // 0x1415dd15e: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4664;

    // 0x1415dd16b: mov rax, r8
    rax = v5609;

    // 0x1415dd17f: or rsi, rax
    rsi = v5613;

    // 0x1415dd182: mov rax, rdx
    rax = v5599;

    // 0x1415dd1c1: or rsi, rax
    rsi = v5724;

    // 0x1415dd1c4: mov r9, qword ptr [rbp - 0x1b0]
    r9 = v3264;

    // 0x1415dd1e1: mov rdx, r8
    rdx = v5779;

    // 0x1415dd1f5: or rsi, rdx
    rsi = v5783;

    // 0x1415dd202: mov rdi, r9
    rdi = v5747;

    // 0x1415dd243: or rsi, rax
    rsi = v5919;

    // 0x1415dd246: mov rdx, rdi
    rdx = v5830;

    // 0x1415dd250: mov rax, rcx
    rax = v5954;

    // 0x1415dd253: mov r8, rcx
    r8 = v5954;

    // 0x1415dd267: or rsi, rax
    rsi = v5960;

    // 0x1415dd2ad: or rsi, rax
    rsi = v6089;

    // 0x1415dd2ba: mov rdx, rsi
    rdx = v6105;

    // 0x1415dd2bd: mov r8, rsi
    r8 = v6105;

    // 0x1415dd2c4: xor rdx, rax
    rdx = v6112;

    // 0x1415dd2cb: mov rcx, rdx
    rcx = v6136;

    // 0x1415dd2d2: mov r11, rdx
    r11 = v6136;

    // 0x1415dd2e6: xor r8, rsi
    r8 = v6165;

    // 0x1415dd2ed: mov rcx, r8
    rcx = v6174;

    // 0x1415dd2f4: mov r9, r8
    r9 = v6174;

    // 0x1415dd350: mov rdi, r12
    rdi = v5293;

    // 0x1415dd423: mov rdx, r10
    rdx = v5397;

    // 0x1415dd42a: mov rsi, r13
    rsi = v3884;

    // 0x1415dd42d: mov r11, r13
    r11 = v3884;

    // 0x1415dd465: mov r13, qword ptr [rbp - 0x1b0]
    r13 = v3264;

    // 0x1415dd4cf: mov rdx, r10
    rdx = v5397;

    // 0x1415dd4d6: mov rsi, r11
    rsi = v6690;

    // 0x1415dd4e6: mov rdx, r9
    rdx = v6987;

    // 0x1415dd4ed: or r15, rdx
    r15 = v6991;

    // 0x1415dd4fa: mov rdx, r10
    rdx = v5397;

    // 0x1415dd501: mov r8, r11
    r8 = v6690;

    // 0x1415dd53e: or r15, rcx
    r15 = v7125;

    // 0x1415dd552: mov rdx, r8
    rdx = v7165;

    // 0x1415dd566: or r15, rdx
    r15 = v7169;

    // 0x1415dd5ab: or r15, rcx
    r15 = v7303;

    // 0x1415dd5ae: mov rdx, r10
    rdx = v5397;

    // 0x1415dd5b5: mov rsi, r11
    rsi = v6690;

    // 0x1415dd5c5: mov rdx, r8
    rdx = v7345;

    // 0x1415dd5d9: or r15, rdx
    r15 = v7349;

    // 0x1415dd5e6: mov r9, r10
    r9 = v5397;

    // 0x1415dd5ed: mov rdx, r11
    rdx = v6690;

    // 0x1415dd62d: or r15, rcx
    r15 = v7483;

    // 0x1415dd63d: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3575;

    // 0x1415dd647: mov rcx, rdx
    rcx = v7525;

    // 0x1415dd64e: or r15, rcx
    r15 = v7529;

    // 0x1415dd690: or r15, rcx
    r15 = v7640;

    // 0x1415dd69d: mov rsi, r15
    rsi = v7647;

    // 0x1415dd6a0: xor rsi, rdx
    rsi = v7654;

    // 0x1415dd6a7: mov rcx, rsi
    rcx = v7665;

    // 0x1415dd6ae: mov r10, rsi
    r10 = v7665;

    // 0x1415dd6b5: shr r10, cl
    r10 = v7680;

    // 0x1415dd6c2: mov r8, r15
    r8 = v7647;

    // 0x1415dd6c5: xor r8, rdi
    r8 = v7694;

    // 0x1415dd6cc: mov rcx, r8
    rcx = v7705;

    // 0x1415dd6d3: mov r9, r8
    r9 = v7705;

    // 0x1415dd6ee: mov r11, r10
    r11 = v7741;

    // 0x1415dd722: mov r9, qword ptr [rbp - 0x48]
    r9 = v6105;

    // 0x1415dd726: mov rsi, r9
    rsi = v7815;

    // 0x1415dd729: xor rsi, rdx
    rsi = v7813;

    // 0x1415dd730: mov rcx, rsi
    rcx = v7826;

    // 0x1415dd737: mov rdi, rsi
    rdi = v7826;

    // 0x1415dd748: mov r10, qword ptr [rbp - 0x40]
    r10 = v6210;

    // 0x1415dd76e: mov r8, rdx
    r8 = v7912;

    // 0x1415dd77f: mov rsi, r9
    rsi = v7815;

    // 0x1415dd782: xor rsi, rdx
    rsi = v7927;

    // 0x1415dd789: mov rcx, rsi
    rcx = v7938;

    // 0x1415dd790: mov rdi, rsi
    rdi = v7938;

    // 0x1415dd7dc: mov rsi, r15
    rsi = v7647;

    // 0x1415dd7df: xor rsi, rax
    rsi = v8049;

    // 0x1415dd7e6: mov rcx, rsi
    rcx = v8060;

    // 0x1415dd7ed: mov rdi, rsi
    rdi = v8060;

    // 0x1415dd83a: mov rsi, r15
    rsi = v7647;

    // 0x1415dd83d: xor rsi, rax
    rsi = v8166;

    // 0x1415dd844: mov rcx, rsi
    rcx = v8177;

    // 0x1415dd84b: mov rdi, rsi
    rdi = v8177;

    // 0x1415dd892: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3556;

    // 0x1415dd896: imul rcx, rax
    rcx = v8290;

    // 0x1415dd89e: mov r14, rax
    r14 = v8283;

    // 0x1415dd8a8: sub rdx, qword ptr [rbp - 0x20]
    rdx = t16;

    // 0x1415dd8ac: sub rdx, rcx
    rdx = t17;

    // 0x1415dd8af: mov r13, qword ptr [rbp - 0x50]
    r13 = v2901;

    // 0x1415dd8b3: imul rdx, r13
    rdx = v8319;

    // 0x1415dd8bb: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3025;

    // 0x1415dd8bf: mov eax, ecx
    rax = t18;

    // 0x1415dd8c6: and eax, edx
    rax = t19;

    // 0x1415dd8ce: lea r8d, [rcx + 0xc]
    r8 = t20;

    // 0x1415dd8d2: and r8d, edx
    r8 = t21;

    // 0x1415dd8d5: mov rsi, rcx
    rsi = v8344;

    // 0x1415dd8d8: mov rdi, rcx
    rdi = v8344;

    // 0x1415dd8db: shr rsi, 0x1a
    rsi = t22;

    // 0x1415dd8df: mov ecx, esi
    rcx = t23;

    // 0x1415dd8e8: and ecx, edx
    rcx = t24;

    // 0x1415dd8f6: setb cl
    rcx = t25;

    // 0x1415dd8f9: lea edx, [rcx + rsi]
    rdx = t26;

    // 0x1415dd8fc: mov rsi, rdx
    rsi = v8435;

    // 0x1415dd8ff: shl rsi, 0x1a
    rsi = t27;

    // 0x1415dd903: or r8, rsi
    r8 = t28;

    // 0x1415dd906: mov rsi, rdi
    rsi = v8379;

    // 0x1415dd909: shr rsi, 0x34
    rsi = t29;

    // 0x1415dd90d: mov rdi, rsi
    rdi = v8455;

    // 0x1415dd91f: sete sil
    rsi = t30;

    // 0x1415dd923: and esi, ecx
    rsi = t31;

    // 0x1415dd925: add esi, edi
    rsi = t32;

    // 0x1415dd927: shl rsi, 0x34
    rsi = t33;

    // 0x1415dd935: and r8, rcx
    r8 = t34;

    // 0x1415dd93f: sub r8, rdi
    r8 = t35;

    // 0x1415dd942: add r8, rsi
    r8 = t36;

    // 0x1415dd94f: mov rax, qword ptr [rbp - 0x10]
    rax = v2818;

    // 0x1415dd956: mov rdx, qword ptr [rbp - 0x1a8]
    rdx = v3064;

    // 0x1415dd97d: mov rcx, rdi
    rcx = v8524;

    // 0x1415dd9ad: mov r10, r12
    r10 = v8629;

    // 0x1415dd9b0: xor r10, rsi
    r10 = v8631;

    // 0x1415dd9b7: mov rcx, r10
    rcx = v8642;

    // 0x1415dd9be: mov rax, r10
    rax = v8642;

    // 0x1415dd9d5: mov r11, r12
    r11 = v8629;

    // 0x1415dd9d8: xor r11, r10
    r11 = v8678;

    // 0x1415dd9df: mov rcx, r11
    rcx = v8689;

    // 0x1415dd9e6: mov rbx, r11
    rbx = v8689;

    // 0x1415dda02: imul r8, r14
    r8 = v8534;

    // 0x1415dda1b: mov rsi, rdi
    rsi = v8752;

    // 0x1415dda1e: sub rsi, r8
    rsi = t37;

    // 0x1415dda21: add r8, rcx
    r8 = t38;

    // 0x1415dda24: imul rsi, r13
    rsi = v8773;

    // 0x1415dda28: imul r9, r14
    r9 = v8573;

    // 0x1415dda2c: mov r10, rdi
    r10 = v8752;

    // 0x1415dda36: imul r10, r13
    r10 = v8799;

    // 0x1415dda3d: mov rdi, rax
    rdi = v8718;

    // 0x1415dda68: mov rax, r12
    rax = v8629;

    // 0x1415dda72: mov rbx, r12
    rbx = v8629;

    // 0x1415dda75: xor rbx, r11
    rbx = v8859;

    // 0x1415dda7c: mov rcx, rbx
    rcx = v8883;

    // 0x1415dda83: mov r14, rbx
    r14 = v8883;

    // 0x1415dda97: mov r12, rdi
    r12 = v8829;

    // 0x1415ddac3: mov rbx, rax
    rbx = v8861;

    // 0x1415ddac6: xor rbx, rdi
    rbx = v8973;

    // 0x1415ddacd: mov rcx, rbx
    rcx = v8984;

    // 0x1415ddad4: mov r14, rbx
    r14 = v8984;

    // 0x1415ddafb: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3532;

    // 0x1415ddaff: mov rax, qword ptr [rbp - 0x38]
    rax = v8292;

    // 0x1415ddb03: lea r11, [rax + rdi]
    r11 = t39;

    // 0x1415ddb07: mov rax, qword ptr [rbp - 0x28]
    rax = v8329;

    // 0x1415ddb33: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v8610;

    // 0x1415ddb3a: imul rcx, rax
    rcx = v9104;

    // 0x1415ddb3e: mov rax, qword ptr [rbp - 0x30]
    rax = v2880;

    // 0x1415ddb6c: mov r10, rdi
    r10 = v9164;

    // 0x1415ddb6f: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2867;

    // 0x1415ddb73: imul rcx, rdi
    rcx = v9156;

    // 0x1415ddb9c: imul rax, qword ptr [rbp - 0x50]
    rax = v9211;

    // 0x1415ddbab: mov rcx, qword ptr [rbp - 0x18]
    rcx = v8799;

    // 0x1415ddbb2: imul rcx, rdi
    rcx = v9244;

    // 0x1415ddbd6: mov rcx, r8
    rcx = v9182;

    // 0x1415ddbf7: or r10, rdx
    r10 = v9356;

    // 0x1415ddbfc: mov rdx, r8
    rdx = v9182;

    // 0x1415ddc2d: or r10, rsi
    r10 = v9441;

    // 0x1415ddc3c: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3103;

    // 0x1415ddc43: mov rax, rcx
    rax = v9477;

    // 0x1415ddc57: mov rsi, r8
    rsi = v9502;

    // 0x1415ddc65: mov rdx, rdi
    rdx = v9515;

    // 0x1415ddc7a: add rdx, r10
    rdx = v9528;

    // 0x1415ddc7d: mov r12, rdx
    r12 = v9543;

    // 0x1415ddc80: add rdx, rsi
    rdx = v9508;

    // 0x1415ddc86: mov r11, rdx
    r11 = v9553;

    // 0x1415ddcb8: mov r9, r11
    r9 = v9570;

    // 0x1415ddd10: mov rax, qword ptr [rbp - 0xb8]
    rax = v3103;

    // 0x1415ddd34: mov rsi, r11
    rsi = v9570;

    // 0x1415dde48: btr r14, 0x3f
    r14 = v10096;

    // 0x1415dde57: mov rcx, qword ptr [rbp - 0x198]
    rcx = v9457;

    // 0x1415dde5e: sub r14, rcx
    r14 = v10270;

    // 0x1415dde61: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2901;

    // 0x1415dde65: imul r14, rsi
    r14 = v10290;

    // 0x1415dde69: add r14, rcx
    r14 = v10300;

    // 0x1415dde6c: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v9223;

    // 0x1415dde73: mov rdx, qword ptr [rbp - 0x18]
    rdx = v9252;

    // 0x1415dde7b: mov rax, qword ptr [rbp - 0x60]
    rax = v3025;

    // 0x1415dde7f: add eax, 8
    rax = t40;

    // 0x1415dde87: and eax, edi
    rax = t41;

    // 0x1415dde8f: mov rcx, qword ptr [rbp - 0x110]
    rcx = v8381;

    // 0x1415dde96: adc ecx, 0
    rcx = t42;

    // 0x1415dde99: mov edx, ecx
    rdx = t42;

    // 0x1415dde9b: shl rcx, 0x1a
    rcx = t43;

    // 0x1415dde9f: or rax, rcx
    rax = t44;

    // 0x1415ddea2: and edx, edi
    rdx = t45;

    // 0x1415ddeaa: mov rcx, qword ptr [rbp - 0x248]
    rcx = v8455;

    // 0x1415ddeb1: adc cx, 0
    rcx = t46;

    // 0x1415ddeb5: movzx ecx, cx
    rcx = t47;

    // 0x1415ddeb8: shl rcx, 0x34
    rcx = t48;

    // 0x1415ddec6: and rax, rdx
    rax = t49;

    // 0x1415dded0: sub rax, r12
    rax = t50;

    // 0x1415dded3: add rax, rcx
    rax = t51;

    // 0x1415dded6: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v8307;

    // 0x1415ddedd: imul rax, rcx
    rax = v10439;

    // 0x1415ddee1: mov rcx, qword ptr [rbp - 0x78]
    rcx = v8752;

    // 0x1415ddee5: sub rcx, rax
    rcx = t52;

    // 0x1415ddee8: add rax, r12
    rax = t53;

    // 0x1415ddeeb: imul rcx, rsi
    rcx = v10455;

    // 0x1415ddf03: mov rcx, qword ptr [rbp - 0x28]
    rcx = v9182;

    // 0x1415ddf07: mov rax, rcx
    rax = v10490;

    // 0x1415ddf0d: mov rsi, rax
    rsi = v10494;

    // 0x1415ddf17: mov rdx, rcx
    rdx = v10490;

    // 0x1415ddf22: mov rbx, rcx
    rbx = v10490;

    // 0x1415ddf2e: mov r8, rdx
    r8 = v10516;

    // 0x1415ddf3f: or rcx, rax
    rcx = v10527;

    // 0x1415ddf42: mov rax, r12
    rax = v10429;

    // 0x1415ddf52: mov r11, qword ptr [rbp - 0x38]
    r11 = v9086;

    // 0x1415ddf56: imul rax, r11
    rax = v10581;

    // 0x1415ddf5d: mov r13, qword ptr [rbp - 0x58]
    r13 = v2867;

    // 0x1415ddf61: imul rax, r13
    rax = v10605;

    // 0x1415ddf88: mov r9, r10
    r9 = v10619;

    // 0x1415ddf8b: xor r9, r8
    r9 = v10655;

    // 0x1415ddf92: mov rcx, r9
    rcx = v10666;

    // 0x1415ddf99: mov rsi, r9
    rsi = v10666;

    // 0x1415ddfa3: or rax, rdi
    rax = v10623;

    // 0x1415ddfb7: mov r8, r10
    r8 = v10619;

    // 0x1415ddfba: xor r8, rdi
    r8 = v10713;

    // 0x1415ddfc1: mov rcx, r8
    rcx = v10724;

    // 0x1415ddfc8: mov rbx, r8
    rbx = v10724;

    // 0x1415ddfdf: mov r9, rdx
    r9 = v10589;

    // 0x1415ddfe5: mov r8, rbx
    r8 = v10760;

    // 0x1415de01a: mov rsi, r10
    rsi = v10619;

    // 0x1415de01d: xor rsi, rdx
    rsi = v10829;

    // 0x1415de024: mov rcx, rsi
    rcx = v10851;

    // 0x1415de02b: mov rdi, rsi
    rdi = v10851;

    // 0x1415de03f: mov r14, r8
    r14 = v10789;

    // 0x1415de072: mov rdi, r10
    rdi = v10619;

    // 0x1415de075: xor rdi, rsi
    rdi = v10947;

    // 0x1415de07c: mov rcx, rdi
    rcx = v10958;

    // 0x1415de083: mov r8, rdi
    r8 = v10958;

    // 0x1415de0ca: mov rdx, r12
    rdx = v10764;

    // 0x1415de0cd: imul rdx, rcx
    rdx = v11072;

    // 0x1415de0d4: mov r8, rdx
    r8 = v11078;

    // 0x1415de0e1: mov r10, qword ptr [rbp - 0x10]
    r10 = v2818;

    // 0x1415de0e8: mov rdx, qword ptr [rbp - 0x1a8]
    rdx = v3064;

    // 0x1415de10d: imul rdi, rcx
    rdi = v11129;

    // 0x1415de111: mov rcx, rdx
    rcx = v11099;

    // 0x1415de12a: imul r8, r13
    r8 = v11086;

    // 0x1415de135: imul rdx, r13
    rdx = v11169;

    // 0x1415de140: mov rdx, qword ptr [rbp - 0x240]
    rdx = v3116;

    // 0x1415de147: mov ebx, edx
    rbx = t54;

    // 0x1415de149: neg ebx
    rbx = t55;

    // 0x1415de14b: mov esi, ebx
    rsi = t55;

    // 0x1415de14d: shr esi, 0x1e
    rsi = t56;

    // 0x1415de150: mov rcx, qword ptr [rbp - 0x238]
    rcx = v9058;

    // 0x1415de15e: shr ebx, 0xf
    rbx = t57;

    // 0x1415de16c: sub ecx, edx
    rcx = t58;

    // 0x1415de16e: and ecx, r9d
    rcx = t59;

    // 0x1415de176: seta dil
    rdi = t60;

    // 0x1415de17a: add ebx, edi
    rbx = t61;

    // 0x1415de17f: add eax, ebx
    rax = t61;

    // 0x1415de181: and r9d, eax
    r9 = t62;

    // 0x1415de188: seta r8b
    r8 = t63;

    // 0x1415de192: sete bl
    rbx = t64;

    // 0x1415de195: and dil, bl
    rdi = t65;

    // 0x1415de198: or dil, r8b
    rdi = t66;

    // 0x1415de19b: add dil, sil
    rdi = t67;

    // 0x1415de1a2: setne sil
    rsi = t68;

    // 0x1415de1a6: lea ebx, [rsi + rax]
    rbx = t69;

    // 0x1415de1af: setne bl
    rbx = t70;

    // 0x1415de1b2: sete r8b
    r8 = t71;

    // 0x1415de1b6: shl eax, 0xf
    rax = t72;

    // 0x1415de1b9: or eax, ecx
    rax = t73;

    // 0x1415de1bb: and sil, r8b
    rsi = t74;

    // 0x1415de1be: or sil, bl
    rsi = t75;

    // 0x1415de1c1: add sil, dil
    rsi = t76;

    // 0x1415de1c4: movzx ecx, dil
    rcx = t77;

    // 0x1415de1c8: shl ecx, 0x1e
    rcx = t78;

    // 0x1415de1cb: and eax, 0x3fffffff
    rax = t79;

    // 0x1415de1d0: or eax, ecx
    rax = t80;

    // 0x1415de1d2: dec sil
    rsi = t81;

    // 0x1415de1d5: and sil, 2
    rsi = t82;

    // 0x1415de1d9: shr sil, 1
    rsi = t83;

    // 0x1415de1e5: add ecx, edx
    rcx = t84;

    // 0x1415de1e7: add ecx, 0x778a3fd
    rcx = t85;

    // 0x1415de1f4: mov ebx, ecx
    rbx = t85;

    // 0x1415de1f6: shr ebx, 0x1f
    rbx = t86;

    // 0x1415de203: mov r11, rax
    r11 = v11452;

    // 0x1415de206: xor r11, r8
    r11 = t87;

    // 0x1415de209: imul r11, r8
    r11 = t88;

    // 0x1415de20d: mov rcx, r11
    rcx = v11539;

    // 0x1415de210: shr rcx, 0x3c
    rcx = t89;

    // 0x1415de214: mov rdi, r11
    rdi = v11539;

    // 0x1415de217: shr rdi, 0x20
    rdi = t90;

    // 0x1415de21b: shr rdi, cl
    rdi = t91;

    // 0x1415de21e: mov r9d, ebx
    r9 = t86;

    // 0x1415de221: and r9b, sil
    r9 = t92;

    // 0x1415de224: xor r9b, sil
    r9 = t93;

    // 0x1415de227: xor rdi, r11
    rdi = t94;

    // 0x1415de22a: imul rdi, r8
    rdi = t95;

    // 0x1415de238: mov r11, rax
    r11 = v11452;

    // 0x1415de23b: xor r11, r8
    r11 = t96;

    // 0x1415de23e: imul r11, r8
    r11 = t97;

    // 0x1415de242: mov rcx, r11
    rcx = v11606;

    // 0x1415de245: shr rcx, 0x3c
    rcx = t98;

    // 0x1415de249: mov rsi, r11
    rsi = v11606;

    // 0x1415de24c: shr rsi, 0x20
    rsi = t99;

    // 0x1415de250: shr rsi, cl
    rsi = t100;

    // 0x1415de253: xor rsi, r11
    rsi = t101;

    // 0x1415de256: imul rsi, r8
    rsi = t102;

    // 0x1415de25a: xor rdi, rsi
    rdi = t103;

    // 0x1415de267: mov r14, rax
    r14 = v11452;

    // 0x1415de26a: xor r14, r11
    r14 = t104;

    // 0x1415de26d: imul r14, r11
    r14 = t105;

    // 0x1415de271: mov rcx, r14
    rcx = v11664;

    // 0x1415de274: shr rcx, 0x3c
    rcx = t106;

    // 0x1415de278: mov r8, r14
    r8 = v11664;

    // 0x1415de27b: shr r8, 0x20
    r8 = t107;

    // 0x1415de27f: shr r8, cl
    r8 = t108;

    // 0x1415de28c: xor r12, rdi
    r12 = t109;

    // 0x1415de28f: xor r8, r14
    r8 = t110;

    // 0x1415de292: imul r8, r11
    r8 = t111;

    // 0x1415de296: xor r8, rsi
    r8 = t112;

    // 0x1415de2a3: xor rax, rdi
    rax = t113;

    // 0x1415de2a6: imul rax, rdi
    rax = t114;

    // 0x1415de2aa: mov rcx, rax
    rcx = v11729;

    // 0x1415de2ad: shr rcx, 0x3c
    rcx = t115;

    // 0x1415de2b1: mov r11, rax
    r11 = v11729;

    // 0x1415de2b4: shr r11, 0x20
    r11 = t116;

    // 0x1415de2b8: shr r11, cl
    r11 = t117;

    // 0x1415de2c5: xor rcx, r8
    rcx = t118;

    // 0x1415de2c8: or rcx, r12
    rcx = t119;

    // 0x1415de2cb: xor r11, rax
    r11 = t120;

    // 0x1415de2ce: imul r11, rdi
    r11 = t121;

    // 0x1415de2d2: xor r11, rsi
    r11 = t122;

    // 0x1415de2df: xor rax, r11
    rax = t123;

    // 0x1415de2e2: or rax, rcx
    rax = t124;

    // 0x1415de2e5: setne al
    rax = t125;

    // 0x1415de2f2: xor r15, rdi
    r15 = v11810;

    // 0x1415de2f9: mov rcx, r15
    rcx = v11819;

    // 0x1415de300: mov rsi, r15
    rsi = v11819;

    // 0x1415de322: mov rdx, qword ptr [rbp - 0x140]
    rdx = v4262;

    // 0x1415de329: xor rdx, r8
    rdx = v11866;

    // 0x1415de330: mov rcx, rdx
    rcx = v11877;

    // 0x1415de337: mov rdi, rdx
    rdi = v11877;

    // 0x1415de34e: mov r14, qword ptr [rbp - 0x48]
    r14 = v6105;

    // 0x1415de352: xor r14, r11
    r14 = v11913;

    // 0x1415de359: mov rcx, r14
    rcx = v11924;

    // 0x1415de360: mov rdx, r14
    rdx = v11924;

    // 0x1415de38c: mov r15, rdx
    r15 = v11998;

    // 0x1415de3a0: mov rdx, qword ptr [rbp - 0x28]
    rdx = v9182;

    // 0x1415de3a4: mov rsi, rdx
    rsi = v12021;

    // 0x1415de3a7: xor rsi, rdi
    rsi = v12019;

    // 0x1415de3ae: mov rcx, rsi
    rcx = v12032;

    // 0x1415de3b5: mov r8, rsi
    r8 = v12032;

    // 0x1415de3cc: mov r14, rdx
    r14 = v12021;

    // 0x1415de3cf: xor r14, r11
    r14 = v12068;

    // 0x1415de3d6: mov rcx, r14
    rcx = v12079;

    // 0x1415de3dd: mov rsi, r14
    rsi = v12079;

    // 0x1415de3f2: not r9b
    r9 = t126;

    // 0x1415de3f5: and al, r9b
    rax = t127;

    // 0x1415de3f8: and bl, al
    rbx = t128;

    // 0x1415de3fc: movzx r9d, bl
    r9 = t129;

    // 0x1415de40e: mov r12, r9
    r12 = v12148;

    // 0x1415de411: imul r12, rax
    r12 = t130;

    // 0x1415de42a: imul r10, r9
    r10 = t131;

    // 0x1415de43b: add rax, r10
    rax = t132;

    // 0x1415de43e: imul rax, qword ptr [rbp - 0xb0]
    rax = v12189;

    // 0x1415de446: mov rdi, rax
    rdi = v12197;

    // 0x1415de473: mov r9, rdx
    r9 = v12021;

    // 0x1415de476: xor r9, r8
    r9 = v12251;

    // 0x1415de47d: mov rcx, r9
    rcx = v12262;

    // 0x1415de484: mov r11, r9
    r11 = v12262;

    // 0x1415de4a5: sete bl
    rbx = t133;

    // 0x1415de4b5: mov r9, rdx
    r9 = v12021;

    // 0x1415de4b8: xor r9, r8
    r9 = v12325;

    // 0x1415de4bf: mov rcx, r9
    rcx = v12336;

    // 0x1415de4c6: mov r11, r9
    r11 = v12336;

    // 0x1415de4d7: and bl, al
    rbx = t133;

    // 0x1415de501: mov r9, rdx
    r9 = v12021;

    // 0x1415de504: xor r9, r8
    r9 = v12418;

    // 0x1415de50b: mov rcx, r9
    rcx = v12429;

    // 0x1415de512: mov rax, r9
    rax = v12429;

    // 0x1415de519: shr rax, cl
    rax = v12444;

    // 0x1415de529: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3144;

    // 0x1415de530: mov r14, rdx
    r14 = v12467;

    // 0x1415de533: xor r14, r11
    r14 = t134;

    // 0x1415de536: imul r14, r11
    r14 = t135;

    // 0x1415de53a: mov rcx, r14
    rcx = v12478;

    // 0x1415de53d: shr rcx, 0x3c
    rcx = t136;

    // 0x1415de541: mov r9, r14
    r9 = v12478;

    // 0x1415de544: shr r9, 0x20
    r9 = t137;

    // 0x1415de548: shr r9, cl
    r9 = t138;

    // 0x1415de552: mov r15, rax
    r15 = v12511;

    // 0x1415de55c: xor r9, r14
    r9 = t139;

    // 0x1415de55f: imul r9, r11
    r9 = t140;

    // 0x1415de56d: mov r8, rdx
    r8 = v12467;

    // 0x1415de570: xor r8, rsi
    r8 = t141;

    // 0x1415de573: imul r8, rsi
    r8 = t142;

    // 0x1415de577: mov rcx, r8
    rcx = v12553;

    // 0x1415de57a: shr rcx, 0x3c
    rcx = t143;

    // 0x1415de57e: mov r11, r8
    r11 = v12553;

    // 0x1415de581: shr r11, 0x20
    r11 = t144;

    // 0x1415de585: shr r11, cl
    r11 = t145;

    // 0x1415de588: xor r11, r8
    r11 = t146;

    // 0x1415de58b: imul r11, rsi
    r11 = t147;

    // 0x1415de599: sub r10, rdi
    r10 = t148;

    // 0x1415de5a9: add rsi, r10
    rsi = t149;

    // 0x1415de5b7: mov r8, qword ptr [rbp - 0x50]
    r8 = v2901;

    // 0x1415de5c1: sub r10, rsi
    r10 = v12613;

    // 0x1415de5ce: add rsi, r10
    rsi = t150;

    // 0x1415de5db: imul rsi, rax
    rsi = v12675;

    // 0x1415de5df: mov rdi, rsi
    rdi = v12696;

    // 0x1415de5e9: xor r11, r9
    r11 = t151;

    // 0x1415de5f9: sete al
    rax = t152;

    // 0x1415de609: mov r11, rdx
    r11 = v12467;

    // 0x1415de60c: xor r11, rsi
    r11 = t153;

    // 0x1415de60f: imul r11, rsi
    r11 = t154;

    // 0x1415de613: mov rcx, r11
    rcx = v12747;

    // 0x1415de616: shr rcx, 0x3c
    rcx = t155;

    // 0x1415de61a: mov r14, r11
    r14 = v12747;

    // 0x1415de61d: shr r14, 0x20
    r14 = t156;

    // 0x1415de621: shr r14, cl
    r14 = t157;

    // 0x1415de624: xor r14, r11
    r14 = t158;

    // 0x1415de627: imul r14, rsi
    r14 = t159;

    // 0x1415de62b: xor r14, r9
    r14 = t160;

    // 0x1415de63d: sete sil
    rsi = t161;

    // 0x1415de641: mov r15, rsi
    r15 = v12811;

    // 0x1415de652: mov r11, rdx
    r11 = v12467;

    // 0x1415de655: xor r11, rsi
    r11 = t162;

    // 0x1415de658: imul r11, rsi
    r11 = t163;

    // 0x1415de65c: mov rcx, r11
    rcx = v12837;

    // 0x1415de65f: shr rcx, 0x3c
    rcx = t164;

    // 0x1415de663: mov r14, r11
    r14 = v12837;

    // 0x1415de666: shr r14, 0x20
    r14 = t165;

    // 0x1415de66a: shr r14, cl
    r14 = t166;

    // 0x1415de66d: xor r14, r11
    r14 = t167;

    // 0x1415de670: imul r14, rsi
    r14 = t168;

    // 0x1415de674: mov esi, eax
    rsi = t169;

    // 0x1415de676: and sil, r15b
    rsi = t170;

    // 0x1415de679: and sil, r8b
    rsi = t171;

    // 0x1415de67c: xor r14, r9
    r14 = t172;

    // 0x1415de68f: sete r13b
    r13 = t173;

    // 0x1415de6a4: mov rax, rdx
    rax = v12467;

    // 0x1415de6a7: xor rax, r11
    rax = t174;

    // 0x1415de6aa: imul rax, r11
    rax = t175;

    // 0x1415de6ae: mov rcx, rax
    rcx = v12938;

    // 0x1415de6b1: shr rcx, 0x3c
    rcx = t176;

    // 0x1415de6b5: mov r14, rax
    r14 = v12938;

    // 0x1415de6b8: shr r14, 0x20
    r14 = t177;

    // 0x1415de6bc: shr r14, cl
    r14 = t178;

    // 0x1415de6bf: xor r14, rax
    r14 = t179;

    // 0x1415de6c2: imul r14, r11
    r14 = t180;

    // 0x1415de6c6: xor r14, r9
    r14 = t181;

    // 0x1415de6c9: add r14, r10
    r14 = t182;

    // 0x1415de6cc: sub r14, rdi
    r14 = t183;

    // 0x1415de6d9: add r9, r14
    r9 = t184;

    // 0x1415de6e6: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v10619;

    // 0x1415de6ed: mov r14, rbx
    r14 = v13013;

    // 0x1415de6f0: xor r14, r11
    r14 = v13011;

    // 0x1415de6f7: mov rcx, r14
    rcx = v13024;

    // 0x1415de6fe: mov rdi, r14
    rdi = v13024;

    // 0x1415de715: mov rdx, qword ptr [rbp - 0x190]
    rdx = v8629;

    // 0x1415de71c: xor rdx, r14
    rdx = v13060;

    // 0x1415de723: mov rcx, rdx
    rcx = v13071;

    // 0x1415de72a: mov r8, rdx
    r8 = v13071;

    // 0x1415de757: mov r11, rbx
    r11 = v13013;

    // 0x1415de75a: xor r11, rax
    r11 = v13133;

    // 0x1415de761: mov rcx, r11
    rcx = v13144;

    // 0x1415de768: mov r14, r11
    r14 = v13144;

    // 0x1415de791: mov r15, rbx
    r15 = v13013;

    // 0x1415de794: xor r15, rax
    r15 = v13202;

    // 0x1415de79b: mov rcx, r15
    rcx = v13213;

    // 0x1415de7a2: mov r11, r15
    r11 = v13213;

    // 0x1415de7b3: movzx eax, sil
    rax = t185;

    // 0x1415de7b7: and eax, r13d
    rax = t186;

    // 0x1415de7c1: imul r9, rax
    r9 = t187;

    // 0x1415de7c5: mov rax, qword ptr [rbp - 0x10]
    rax = v2818;

    // 0x1415de7d3: mov r13, qword ptr [rbp - 0x58]
    r13 = v2867;

    // 0x1415de7da: mov rdx, qword ptr [rbp - 0x88]
    rdx = v12696;

    // 0x1415de7e1: lea rax, [rdx + r9]
    rax = t188;

    // 0x1415de7ec: mov rsi, r10
    rsi = v12665;

    // 0x1415de7ef: sub rsi, rax
    rsi = t189;

    // 0x1415de7fc: add rsi, rax
    rsi = t190;

    // 0x1415de809: imul rsi, rax
    rsi = v13333;

    // 0x1415de80d: mov rax, qword ptr [rbp - 0x78]
    rax = v11047;

    // 0x1415de818: lea r15, [r10 + rdi]
    r15 = t191;

    // 0x1415de81c: sub r15, rdx
    r15 = t192;

    // 0x1415de81f: sub r15, r9
    r15 = t193;

    // 0x1415de822: sub r15, rsi
    r15 = t194;

    // 0x1415de82f: add r15, rcx
    r15 = t195;

    // 0x1415de832: imul r15, rax
    r15 = v13406;

    // 0x1415de836: mov rax, qword ptr [rbp - 0x38]
    rax = v9086;

    // 0x1415de83d: mov rdi, r13
    rdi = v13297;

    // 0x1415de844: lea r13, [r10 + r8]
    r13 = t196;

    // 0x1415de848: sub r13, rdx
    r13 = t197;

    // 0x1415de84b: sub r13, r9
    r13 = t198;

    // 0x1415de84e: sub r13, rsi
    r13 = t199;

    // 0x1415de851: sub r13, r15
    r13 = t200;

    // 0x1415de85e: add r13, rcx
    r13 = t201;

    // 0x1415de861: imul r13, rax
    r13 = v13476;

    // 0x1415de88d: mov rax, rbx
    rax = v13013;

    // 0x1415de890: xor rax, r11
    rax = v13523;

    // 0x1415de897: mov rcx, rax
    rcx = v13534;

    // 0x1415de89e: mov rdx, rax
    rdx = v13534;

    // 0x1415de8db: mov rax, rbx
    rax = v13013;

    // 0x1415de8de: xor rax, r8
    rax = v13616;

    // 0x1415de8e5: mov rcx, rax
    rcx = v13627;

    // 0x1415de8ec: mov rdx, rax
    rdx = v13627;

    // 0x1415de922: mov r8, rax
    r8 = v13704;

    // 0x1415de92f: xor rbx, rax
    rbx = v13713;

    // 0x1415de936: mov rcx, rbx
    rcx = v13722;

    // 0x1415de93d: mov rdx, rbx
    rdx = v13722;

    // 0x1415de958: add r10, rdx
    r10 = t202;

    // 0x1415de95b: sub r10, qword ptr [rbp - 0x88]
    r10 = t203;

    // 0x1415de962: sub r10, r9
    r10 = t204;

    // 0x1415de965: sub r10, rsi
    r10 = t205;

    // 0x1415de968: sub r10, r15
    r10 = t206;

    // 0x1415de96b: sub r10, r13
    r10 = t207;

    // 0x1415de978: add rax, r10
    rax = t208;

    // 0x1415de97b: add r12, qword ptr [rbp - 0x260]
    r12 = t209;

    // 0x1415de982: add r12, qword ptr [rbp - 0x288]
    r12 = t210;

    // 0x1415de989: add r12, qword ptr [rbp - 0x280]
    r12 = v13846;

    // 0x1415de990: add r12, qword ptr [rbp - 0x278]
    r12 = t211;

    // 0x1415de997: add r12, rsi
    r12 = t212;

    // 0x1415de99a: add r12, r15
    r12 = t213;

    // 0x1415de99d: add r12, r13
    r12 = t214;

    // 0x1415de9aa: add rcx, r12
    rcx = t215;

    // 0x1415de9b8: add rcx, rax
    rcx = v13896;

    // 0x1415de9cc: mov rcx, qword ptr [rbp - 0x290]
    rcx = v10475;

    // 0x1415de9e5: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v4494;

    // 0x1415de9ec: or rsi, qword ptr [rbp - 0xf0]
    rsi = v4588;

    // 0x1415de9f3: mov rcx, qword ptr [rbp - 0x100]
    rcx = v4385;

    // 0x1415de9fa: or rcx, rsi
    rcx = v13954;

    // 0x1415de9fd: mov rsi, qword ptr [rbp - 0x2e8]
    rsi = v6260;

    // 0x1415dea04: or rsi, rcx
    rsi = v13963;

    // 0x1415dea07: mov rcx, qword ptr [rbp - 0x298]
    rcx = v8257;

    // 0x1415dea0e: or rcx, rsi
    rcx = v13972;

    // 0x1415dea11: mov rsi, qword ptr [rbp - 0x2a8]
    rsi = v8025;

    // 0x1415dea18: or rsi, rcx
    rsi = v13981;

    // 0x1415dea1b: mov rcx, qword ptr [rbp - 0x2c8]
    rcx = v7789;

    // 0x1415dea22: or rcx, rsi
    rcx = v13990;

    // 0x1415dea25: mov rdi, qword ptr [rbp - 0x2a0]
    rdi = v8142;

    // 0x1415dea2c: or rdi, rcx
    rdi = v13999;

    // 0x1415dea2f: mov rsi, qword ptr [rbp - 0x2c0]
    rsi = v7899;

    // 0x1415dea36: or rsi, rdi
    rsi = v14008;

    // 0x1415dea39: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2805;

    // 0x1415dea40: add rcx, rax
    rcx = t216;

    // 0x1415dea43: or rsi, qword ptr [rbp - 0x40]
    rsi = v12595;

    // 0x1415dea4b: add rdx, rsi
    rdx = v13942;

    // 0x1415dea4e: add rax, qword ptr [rbp - 0x60]
    rax = t217;

    // 0x1415dea52: sub rax, rsi
    rax = v14053;

    // 0x1415dea55: sub rcx, rsi
    rcx = v14026;

    // 0x1415dea58: mov rsi, qword ptr [rbp - 0x140]
    rsi = v13258;

    // 0x1415dea5f: or rsi, qword ptr [rbp - 0x150]
    rsi = t218;

    // 0x1415dea6d: imul rax, rsi
    rax = t219;

    // 0x1415dea71: add rdx, rax
    rdx = t220;

    // 0x1415dea74: sub rcx, rax
    rcx = t221;

    // 0x1415dea77: mov rax, qword ptr [rbp - 0x78]
    rax = v13360;

    // 0x1415dea86: or rax, r8
    rax = v14119;

    // 0x1415dea97: imul rcx, rax
    rcx = v14109;

    // 0x1415dea9b: mov rbx, rcx
    rbx = v14162;

    // 0x1415dea9e: mov rax, qword ptr [rbp - 0x180]
    rax = v6076;

    // 0x1415deabb: mov r8, rsi
    r8 = v14185;

    // 0x1415deabe: xor r8, rax
    r8 = v14187;

    // 0x1415deac5: mov rcx, r8
    rcx = v14198;

    // 0x1415deacc: mov rdi, r8
    rdi = v14198;

    // 0x1415deae0: mov r10, rsi
    r10 = v14185;

    // 0x1415deae3: xor r10, r9
    r10 = v14227;

    // 0x1415deaea: mov rcx, r10
    rcx = v14238;

    // 0x1415deaf1: mov r11, r10
    r11 = v14238;

    // 0x1415deafb: add rbx, rdx
    rbx = t222;

    // 0x1415deb2d: mov r9, rsi
    r9 = v14185;

    // 0x1415deb30: xor r9, r8
    r9 = v14324;

    // 0x1415deb37: mov rcx, r9
    rcx = v14335;

    // 0x1415deb3e: mov r10, r9
    r10 = v14335;

    // 0x1415deb69: xor rsi, r9
    rsi = v14391;

    // 0x1415deb70: mov rcx, rsi
    rcx = v14400;

    // 0x1415deb77: mov r10, rsi
    r10 = v14400;

    // 0x1415deb81: or r8, rdx
    r8 = v14317;

    // 0x1415deb9b: or rcx, r8
    rcx = v14429;

    // 0x1415debbd: mov r9, rsi
    r9 = v14489;

    // 0x1415debc0: xor r9, r8
    r9 = v14491;

    // 0x1415debc7: mov rcx, r9
    rcx = v14502;

    // 0x1415debce: mov rdi, r9
    rdi = v14502;

    // 0x1415debd5: shr rdi, cl
    rdi = v14517;

    // 0x1415debe5: mov r11, rsi
    r11 = v14489;

    // 0x1415debe8: xor r11, r10
    r11 = v14538;

    // 0x1415debef: mov rcx, r11
    rcx = v14549;

    // 0x1415debf6: mov r9, r11
    r9 = v14549;

    // 0x1415dec18: mov r10, rsi
    r10 = v14489;

    // 0x1415dec1b: xor r10, r8
    r10 = v14600;

    // 0x1415dec22: mov rcx, r10
    rcx = v14611;

    // 0x1415dec29: mov r11, r10
    r11 = v14611;

    // 0x1415dec57: or r8, rcx
    r8 = v14642;

    // 0x1415dec64: xor rsi, r9
    rsi = v14683;

    // 0x1415dec6b: mov rcx, rsi
    rcx = v14692;

    // 0x1415dec72: mov r10, rsi
    r10 = v14692;

    // 0x1415dec97: or rcx, r8
    rcx = v14676;

    // 0x1415dec9d: mov rcx, qword ptr [rbp - 0x2f0]
    rcx = v7290;

    // 0x1415decbd: mov r9, rsi
    r9 = v14796;

    // 0x1415decc0: xor r9, r8
    r9 = v14798;

    // 0x1415decc7: mov rcx, r9
    rcx = v14809;

    // 0x1415decce: mov rdi, r9
    rdi = v14809;

    // 0x1415decf0: mov r8, rsi
    r8 = v14796;

    // 0x1415decf3: xor r8, rdx
    r8 = v14859;

    // 0x1415decfa: mov rcx, r8
    rcx = v14870;

    // 0x1415ded01: mov r9, r8
    r9 = v14870;

    // 0x1415ded08: shr r9, cl
    r9 = v14885;

    // 0x1415ded22: mov r8, rsi
    r8 = v14796;

    // 0x1415ded25: xor r8, rax
    r8 = v14187;

    // 0x1415ded2c: mov rcx, r8
    rcx = v14935;

    // 0x1415ded33: mov r9, r8
    r9 = v14935;

    // 0x1415ded5e: xor rsi, r8
    rsi = v14991;

    // 0x1415ded65: mov rcx, rsi
    rcx = v15000;

    // 0x1415ded6c: mov r9, rsi
    r9 = v15000;

    // 0x1415ded76: or rax, rdx
    rax = v14919;

    // 0x1415ded92: or rcx, rax
    rcx = v15029;

    // 0x1415deda6: mov rax, qword ptr [rbp - 0xa0]
    rax = v5906;

    // 0x1415dedc3: mov rdi, rax
    rdi = v15120;

    // 0x1415dedc6: xor rdi, rsi
    rdi = v15122;

    // 0x1415dedcd: mov rcx, rdi
    rcx = v15133;

    // 0x1415dedd4: mov rdx, rdi
    rdx = v15133;

    // 0x1415dedeb: mov r9, rax
    r9 = v15120;

    // 0x1415dedee: xor r9, r8
    r9 = v15169;

    // 0x1415dedf5: mov rcx, r9
    rcx = v15180;

    // 0x1415dedfc: mov rdi, r9
    rdi = v15180;

    // 0x1415dee1e: mov r8, rax
    r8 = v15120;

    // 0x1415dee21: xor r8, rsi
    r8 = v15231;

    // 0x1415dee28: mov rcx, r8
    rcx = v15242;

    // 0x1415dee2f: mov r9, r8
    r9 = v15242;

    // 0x1415dee5d: or rsi, rcx
    rsi = v15273;

    // 0x1415dee6a: xor rax, rdi
    rax = v15314;

    // 0x1415dee71: mov rcx, rax
    rcx = v15323;

    // 0x1415dee78: mov r8, rax
    r8 = v15323;

    // 0x1415dee9b: or rax, rsi
    rax = v15307;

    // 0x1415deec0: mov r14, qword ptr [rbp - 0x10]
    r14 = v2818;

    // 0x1415deeff: mov rax, r13
    rax = v15486;

    // 0x1415def05: mov rbx, rax
    rbx = v15497;

    // 0x1415def08: mov rcx, r12
    rcx = v15472;

    // 0x1415def1c: mov rax, r13
    rax = v15486;

    // 0x1415def26: mov rax, r13
    rax = v15486;

    // 0x1415def29: mov rdi, qword ptr [rbp - 0x20]
    rdi = v12148;

    // 0x1415def2d: mul rdi
    rax = t223;
    rdx = t224;

    // 0x1415def30: mov r10, rax
    r10 = v15538;

    // 0x1415def33: mov rsi, rdx
    rsi = v15539;

    // 0x1415def36: mov rax, r12
    rax = v15472;

    // 0x1415def39: imul rax, rdi
    rax = t225;

    // 0x1415def3d: or rsi, rax
    rsi = t226;

    // 0x1415def4a: mov rdi, rsi
    rdi = v15553;

    // 0x1415def4d: imul rdi, rdx
    rdi = t227;

    // 0x1415def5b: imul r8, r10
    r8 = t228;

    // 0x1415def5f: mov rax, r10
    rax = v15543;

    // 0x1415def62: mul rdx
    rax = t229;
    rdx = t230;

    // 0x1415def65: add rdx, r8
    rdx = t231;

    // 0x1415def68: add rdx, rdi
    rdx = t232;

    // 0x1415def6b: add rax, rbx
    rax = t233;

    // 0x1415def75: adc rdx, rcx
    rdx = t234;

    // 0x1415def89: mov rax, r13
    rax = v15486;

    // 0x1415def8f: mov r8, rax
    r8 = v15639;

    // 0x1415defaa: mov rbx, rcx
    rbx = v15664;

    // 0x1415defb7: imul rsi, rcx
    rsi = t235;

    // 0x1415defbb: mov rax, r10
    rax = v15543;

    // 0x1415defbe: mul rcx
    rax = t236;
    rdx = t237;

    // 0x1415defc1: mov r15, rax
    r15 = v15682;

    // 0x1415defc4: mov r11, rdx
    r11 = v15683;

    // 0x1415defd1: imul rax, r10
    rax = t238;

    // 0x1415defd5: add r11, rax
    r11 = t239;

    // 0x1415defd8: add r11, rsi
    r11 = t240;

    // 0x1415defdb: add r8, r15
    r8 = t241;

    // 0x1415defde: adc rbx, r11
    rbx = t242;

    // 0x1415deff8: mov rax, qword ptr [rbp - 0x70]
    rax = v7912;

    // 0x1415df00a: mov rsi, rax
    rsi = v15770;

    // 0x1415df023: mov rax, r13
    rax = v15486;

    // 0x1415df029: mov r10, rax
    r10 = v15794;

    // 0x1415df02c: mov rdi, qword ptr [rbp - 0x48]
    rdi = v12238;

    // 0x1415df03d: imul rbx, rsi
    rbx = v15721;

    // 0x1415df048: imul r8, rsi
    r8 = v15713;

    // 0x1415df064: sub r15, r8
    r15 = t243;

    // 0x1415df067: sbb r11, rbx
    r11 = t244;

    // 0x1415df06a: add r10, r15
    r10 = t245;

    // 0x1415df074: adc r9, r11
    r9 = t246;

    // 0x1415df077: mov eax, dword ptr [rbp - 0x1b4]
    rax = t247;

    // 0x1415df07d: and al, byte ptr [rbp - 1]
    rax = t248;

    // 0x1415df080: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2901;

    // 0x1415df084: and al, dl
    rax = t249;

    // 0x1415df086: movzx eax, al
    rax = t250;

    // 0x1415df089: mov r8, qword ptr [rbp - 0x18]
    r8 = v12811;

    // 0x1415df08d: and r8d, eax
    r8 = t251;

    // 0x1415df092: mov rsi, r14
    rsi = v15432;

    // 0x1415df097: or r8d, eax
    r8 = t252;

    // 0x1415df0a8: mov rax, r13
    rax = v15486;

    // 0x1415df0ae: mov rbx, rax
    rbx = v15980;

    // 0x1415df0d1: mov rax, qword ptr [rbp - 0x130]
    rax = v2999;

    // 0x1415df0d8: add r15, rax
    r15 = v15877;

    // 0x1415df0db: mov r14, r11
    r14 = v15885;

    // 0x1415df0de: mov rcx, qword ptr [rbp - 0x138]
    rcx = v2942;

    // 0x1415df0e5: adc r14, rcx
    r14 = t253;

    // 0x1415df0e8: add r15, rbx
    r15 = t254;

    // 0x1415df0eb: adc r14, r12
    r14 = t255;

    // 0x1415df0ee: sub r15, r10
    r15 = v16073;

    // 0x1415df0f1: mov rbx, r10
    rbx = v16029;

    // 0x1415df0f8: sbb r14, r9
    r14 = t256;

    // 0x1415df116: mov r13, rax
    r13 = v16126;

    // 0x1415df119: add rdx, rsi
    rdx = v16120;

    // 0x1415df120: add rdi, rdx
    rdi = v16133;

    // 0x1415df123: mov rcx, r14
    rcx = v16110;

    // 0x1415df12a: imul rcx, r8
    rcx = t257;

    // 0x1415df12e: mov rdx, r15
    rdx = v16089;

    // 0x1415df131: imul rdx, r8
    rdx = t258;

    // 0x1415df135: mov r10, rdx
    r10 = v16172;

    // 0x1415df13f: neg r10
    r10 = t259;

    // 0x1415df148: sbb r8, rcx
    r8 = t260;

    // 0x1415df152: add r13, qword ptr [rbp - 0xa0]
    r13 = v15877;

    // 0x1415df159: adc rdi, r11
    rdi = t261;

    // 0x1415df15c: add r13, qword ptr [rbp - 0xe8]
    r13 = t262;

    // 0x1415df163: adc rdi, r12
    rdi = t263;

    // 0x1415df166: sub r13, rbx
    r13 = v16234;

    // 0x1415df169: sbb rdi, r9
    rdi = t264;

    // 0x1415df16c: sub r13, rdx
    r13 = t265;

    // 0x1415df16f: sbb rdi, rcx
    rdi = t266;

    // 0x1415df184: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2867;

    // 0x1415df18c: mov rax, qword ptr [rbp - 0x80]
    rax = v8960;

    // 0x1415df1a6: mov rax, qword ptr [rbp - 0x130]
    rax = v2999;

    // 0x1415df1c8: mov rcx, rdx
    rcx = v16363;

    // 0x1415df1cb: add rcx, rsi
    rcx = v16356;

    // 0x1415df1ce: mov rdx, qword ptr [rbp - 0x138]
    rdx = v2942;

    // 0x1415df1d9: add rdx, rcx
    rdx = v16369;

    // 0x1415df1dc: mov rcx, qword ptr [rbp - 0x50]
    rcx = v16033;

    // 0x1415df1e0: imul rdi, rcx
    rdi = v16274;

    // 0x1415df1e4: imul r13, rcx
    r13 = v16266;

    // 0x1415df1e8: add rax, qword ptr [rbp - 0xa0]
    rax = v15877;

    // 0x1415df1ef: adc rdx, r11
    rdx = t267;

    // 0x1415df1f2: add rax, qword ptr [rbp - 0xe8]
    rax = t268;

    // 0x1415df1f9: adc rdx, r12
    rdx = t269;

    // 0x1415df1fc: mov rsi, qword ptr [rbp - 0x68]
    rsi = v16029;

    // 0x1415df200: sub rax, rsi
    rax = v16417;

    // 0x1415df203: sbb rdx, r9
    rdx = t270;

    // 0x1415df206: sub rax, qword ptr [rbp - 0xa8]
    rax = t271;

    // 0x1415df20d: mov r12, qword ptr [rbp - 0x168]
    r12 = v16166;

    // 0x1415df214: sbb rdx, r12
    rdx = t272;

    // 0x1415df217: sub rax, r13
    rax = t273;

    // 0x1415df21a: sbb rdx, rdi
    rdx = t274;

    // 0x1415df239: mov rcx, qword ptr [rbp - 0x80]
    rcx = v16334;

    // 0x1415df23d: imul rdx, rcx
    rdx = v16477;

    // 0x1415df241: imul rax, rcx
    rax = v16469;

    // 0x1415df245: sub r10, r13
    r10 = t275;

    // 0x1415df248: sbb r8, rdi
    r8 = t276;

    // 0x1415df24b: add r10, r15
    r10 = t277;

    // 0x1415df24e: adc r8, r14
    r8 = t278;

    // 0x1415df251: sub r10, rax
    r10 = t279;

    // 0x1415df254: sbb r8, rdx
    r8 = t280;

    // 0x1415df257: mov r15, r11
    r15 = v16505;

    // 0x1415df266: add rsi, qword ptr [rbp - 0x160]
    rsi = v15597;

    // 0x1415df26d: adc r9, qword ptr [rbp - 0x180]
    r9 = t281;

    // 0x1415df274: add rsi, qword ptr [rbp - 0x178]
    rsi = t282;

    // 0x1415df27b: adc r9, qword ptr [rbp - 0x170]
    r9 = t283;

    // 0x1415df282: add rsi, qword ptr [rbp - 0xa8]
    rsi = t284;

    // 0x1415df289: adc r9, r12
    r9 = t285;

    // 0x1415df28c: add rsi, r13
    rsi = t286;

    // 0x1415df28f: adc r9, rdi
    r9 = t287;

    // 0x1415df292: add rsi, rax
    rsi = t288;

    // 0x1415df295: adc r9, rdx
    r9 = t289;

    // 0x1415df29f: mov rdx, qword ptr [rbp - 0x2b8]
    rdx = v11177;

    // 0x1415df2ab: mov rdx, qword ptr [rbp - 0x2b0]
    rdx = v11192;

    // 0x1415df2b2: movdqu xmm0, xmmword ptr [rdx + rax]
    zmm0 = 0x0;

    // 0x1415df2b7: add rsi, r10
    rsi = v16655;

    // 0x1415df2be: adc r9, r8
    r9 = t290;

    // 0x1415df2c8: mov r13, qword ptr [rbp - 0x20]
    r13 = v12148;

    // 0x1415df2cc: mov eax, r13d
    rax = t129;

    // 0x1415df2cf: xor al, 1
    rax = t291;

    // 0x1415df2d1: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v14079;

    // 0x1415df2d8: or rsi, qword ptr [rbp - 0x40]
    rsi = v16730;

    // 0x1415df2dc: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v8307;

    // 0x1415df2e3: or rsi, rbx
    rsi = t292;

    // 0x1415df2e6: movzx eax, al
    rax = t293;

    // 0x1415df2e9: or rsi, rax
    rsi = t294;

    // 0x1415df2fa: mov r10, qword ptr [rbp - 0xe0]
    r10 = v3012;

    // 0x1415df305: mov rdi, rsi
    rdi = v16752;

    // 0x1415df308: mov r11, rsi
    r11 = v16752;

    // 0x1415df312: imul rdi, r10
    rdi = t295;

    // 0x1415df320: mov rax, rdi
    rax = v16784;

    // 0x1415df323: imul rax, r9
    rax = t296;

    // 0x1415df327: add rax, rdx
    rax = t297;

    // 0x1415df32a: imul rdi, rcx
    rdi = t298;

    // 0x1415df32e: mov rcx, r10
    rcx = v16763;

    // 0x1415df34a: mov rdx, r10
    rdx = v16763;

    // 0x1415df351: add rcx, rdi
    rcx = t299;

    // 0x1415df354: add rdx, rdi
    rdx = t300;

    // 0x1415df357: mov r8, qword ptr [rbp - 0xd8]
    r8 = v13341;

    // 0x1415df35e: imul rcx, r8
    rcx = v16840;

    // 0x1415df362: add rax, rcx
    rax = t301;

    // 0x1415df365: sub rdx, rcx
    rdx = t302;

    // 0x1415df368: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v14137;

    // 0x1415df36f: imul rdx, rsi
    rdx = v16870;

    // 0x1415df373: add rdx, rax
    rdx = t303;

    // 0x1415df37d: mov r14, qword ptr [rbp - 0x60]
    r14 = v3025;

    // 0x1415df381: lea eax, [r14 + 0x28]
    rax = t304;

    // 0x1415df38a: and eax, edx
    rax = t305;

    // 0x1415df392: mov rcx, qword ptr [rbp - 0x110]
    rcx = v8381;

    // 0x1415df399: adc ecx, 0
    rcx = t306;

    // 0x1415df39c: and edx, ecx
    rdx = t307;

    // 0x1415df39e: shl rcx, 0x1a
    rcx = t308;

    // 0x1415df3a2: or rax, rcx
    rax = t309;

    // 0x1415df3ab: mov rcx, qword ptr [rbp - 0x248]
    rcx = v8455;

    // 0x1415df3b2: adc cx, 0
    rcx = t310;

    // 0x1415df3c0: and rax, rdx
    rax = t311;

    // 0x1415df3c3: movzx ecx, cx
    rcx = t312;

    // 0x1415df3c6: shl rcx, 0x34
    rcx = t313;

    // 0x1415df3ca: or rax, rcx
    rax = t314;

    // 0x1415df3cd: mov rdx, qword ptr [rbp - 0x28]
    rdx = v9182;

    // 0x1415df3e2: add rdx, r12
    rdx = v16675;

    // 0x1415df3f6: imul rdi, rax
    rdi = t315;

    // 0x1415df404: imul rax, r9
    rax = t316;

    // 0x1415df408: add r14, rdi
    r14 = t317;

    // 0x1415df40b: mov r10, r11
    r10 = v16771;

    // 0x1415df40e: imul r10, r14
    r10 = t318;

    // 0x1415df412: add rax, r10
    rax = t319;

    // 0x1415df431: or r11, rdx
    r11 = v17033;

    // 0x1415df438: add r11, rdi
    r11 = t320;

    // 0x1415df43b: sub r11, r10
    r11 = t321;

    // 0x1415df43e: mov rcx, r14
    rcx = v17052;

    // 0x1415df441: sub rcx, r10
    rcx = t322;

    // 0x1415df444: imul r11, r8
    r11 = v17133;

    // 0x1415df448: mov rdi, r8
    rdi = v16856;

    // 0x1415df44b: add rax, r11
    rax = t323;

    // 0x1415df44e: sub rcx, r11
    rcx = t324;

    // 0x1415df451: imul rcx, rsi
    rcx = v17165;

    // 0x1415df455: add rcx, rax
    rcx = t325;

    // 0x1415df46a: mov rcx, qword ptr [rbp - 0x358]
    rcx = v3051;

    // 0x1415df47e: mov rax, qword ptr [rbp - 0x360]
    rax = v3038;

    // 0x1415df498: mov r11, rax
    r11 = v17237;

    // 0x1415df4a6: or rcx, qword ptr [rbp - 0x148]
    rcx = v2837;

    // 0x1415df4ad: or rcx, qword ptr [rbp - 0x80]
    rcx = v16334;

    // 0x1415df4b1: or rcx, r15
    rcx = v17265;

    // 0x1415df4b4: mov rax, rcx
    rax = v17272;

    // 0x1415df4be: add rdx, r11
    rdx = v17286;

    // 0x1415df4c1: add rax, r9
    rax = v17198;

    // 0x1415df4c4: adc rdx, r10
    rdx = v17215;

    // 0x1415df4ef: pshufd xmm1, xmm0, 0xee
    zmm1 = 0x0;

    // 0x1415df4f9: mov rdx, qword ptr [rbp - 0x368]
    rdx = v3090;

    // 0x1415df500: sub rdx, r9
    rdx = v17360;

    // 0x1415df508: mov rax, qword ptr [rbp - 0x370]
    rax = v3077;

    // 0x1415df50f: sbb rax, r10
    rax = v17372;

    // 0x1415df516: mov r11, rax
    r11 = v17382;

    // 0x1415df519: mov rax, rcx
    rax = v17272;

    // 0x1415df51f: add rdx, r11
    rdx = v17386;

    // 0x1415df522: add rax, r9
    rax = v17358;

    // 0x1415df536: mov r8, r13
    r8 = v16719;

    // 0x1415df539: mov r15, r13
    r15 = v16719;

    // 0x1415df53c: mov rcx, qword ptr [rbp - 0x238]
    rcx = v9058;

    // 0x1415df551: mov rax, rcx
    rax = v17445;

    // 0x1415df554: mov r9, rcx
    r9 = v17445;

    // 0x1415df57e: add rdx, r9
    rdx = v17474;

    // 0x1415df5a1: add rax, r9
    rax = v17500;

    // 0x1415df5a4: add r10, rax
    r10 = v17504;

    // 0x1415df5ab: mov r15, rbx
    r15 = v16739;

    // 0x1415df5ae: sub r9, r10
    r9 = v17500;

    // 0x1415df5b1: mov rbx, r10
    rbx = v17520;

    // 0x1415df5b4: add r9, r11
    r9 = v17468;

    // 0x1415df5c5: mov r12, qword ptr [rbp - 0x300]
    r12 = v10270;

    // 0x1415df5cc: add r12, rax
    r12 = v17550;

    // 0x1415df5cf: add r10, rax
    r10 = v17504;

    // 0x1415df5d2: mov r11, qword ptr [rbp - 0xb8]
    r11 = v3103;

    // 0x1415df5dd: add rcx, rax
    rcx = v17504;

    // 0x1415df5e0: add rax, r11
    rax = v17568;

    // 0x1415df5e3: mov r11, qword ptr [rbp - 0x40]
    r11 = v12595;

    // 0x1415df5eb: sub r12, r9
    r12 = v17552;

    // 0x1415df5ee: sub r12, rbx
    r12 = v17596;

    // 0x1415df5f1: sub r10, r9
    r10 = v17560;

    // 0x1415df5f4: sub r10, rbx
    r10 = v17612;

    // 0x1415df5f7: sub rcx, r9
    rcx = v17574;

    // 0x1415df5fa: sub rcx, rbx
    rcx = v17628;

    // 0x1415df5fd: sub rax, r9
    rax = v17582;

    // 0x1415df600: sub rax, rbx
    rax = v17644;

    // 0x1415df603: add rbx, rdx
    rbx = v17484;

    // 0x1415df606: add rbx, r9
    rbx = v17592;

    // 0x1415df609: mov rdx, r12
    rdx = v17604;

    // 0x1415df60c: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v14079;

    // 0x1415df613: imul rdx, rsi
    rdx = t326;

    // 0x1415df617: sub r10, rdx
    r10 = t327;

    // 0x1415df61a: sub rcx, rdx
    rcx = t327;

    // 0x1415df61d: sub rax, rdx
    rax = t327;

    // 0x1415df620: mov r9, rbx
    r9 = v17668;

    // 0x1415df623: add r9, rdx
    r9 = v17680;

    // 0x1415df626: mov r13, rdi
    r13 = v17155;

    // 0x1415df629: imul r10, rdi
    r10 = v17684;

    // 0x1415df62d: sub rcx, r10
    rcx = t328;

    // 0x1415df630: sub rax, r10
    rax = t329;

    // 0x1415df633: add r9, r10
    r9 = t330;

    // 0x1415df636: mov rbx, qword ptr [rbp - 0x100]
    rbx = v14119;

    // 0x1415df63d: imul rcx, rbx
    rcx = v17724;

    // 0x1415df641: sub rax, rcx
    rax = t331;

    // 0x1415df644: add r9, rcx
    r9 = t332;

    // 0x1415df647: mov rdi, qword ptr [rbp - 0x108]
    rdi = v13711;

    // 0x1415df652: add r9, rax
    r9 = v17762;

    // 0x1415df65c: mov rax, r8
    rax = v17441;

    // 0x1415df65f: mov rcx, qword ptr [rbp - 0x2d0]
    rcx = v11499;

    // 0x1415df666: imul rax, rcx
    rax = t333;

    // 0x1415df674: mov r8, rcx
    r8 = v17797;

    // 0x1415df677: mov rdx, rcx
    rdx = v17797;

    // 0x1415df67a: imul r8, r10
    r8 = t334;

    // 0x1415df681: imul r10, rcx
    r10 = t335;

    // 0x1415df68f: imul rdx, r9
    rdx = t336;

    // 0x1415df69d: imul rcx, rax
    rcx = t337;

    // 0x1415df6a1: add rcx, rdx
    rcx = t338;

    // 0x1415df6ae: imul rdx, rax
    rdx = t339;

    // 0x1415df6b2: add r8, rdx
    r8 = t340;

    // 0x1415df6b5: mov r12, qword ptr [rbp - 0x240]
    r12 = v3116;

    // 0x1415df6bc: lea rax, [r8 + r12]
    rax = t341;

    // 0x1415df6c0: imul r15, rax
    r15 = v17860;

    // 0x1415df6c4: sub rdx, r15
    rdx = t342;

    // 0x1415df6c7: add rdx, r10
    rdx = t343;

    // 0x1415df6ce: sub rax, r15
    rax = t344;

    // 0x1415df6d1: sub rax, rdx
    rax = v17886;

    // 0x1415df6e2: imul rsi, rax
    rsi = t345;

    // 0x1415df6e6: add r11, r8
    r11 = t346;

    // 0x1415df6e9: sub r11, rdx
    r11 = v17915;

    // 0x1415df6ec: sub r11, r15
    r11 = t347;

    // 0x1415df6ef: sub r11, rsi
    r11 = t348;

    // 0x1415df6fc: add r10, r11
    r10 = t349;

    // 0x1415df6ff: mov r11, r12
    r11 = v17858;

    // 0x1415df702: imul r11, r9
    r11 = t350;

    // 0x1415df706: add r11, r8
    r11 = t351;

    // 0x1415df709: imul r10, r13
    r10 = v17949;

    // 0x1415df70d: sub r11, rdx
    r11 = v17963;

    // 0x1415df710: sub r11, r15
    r11 = t352;

    // 0x1415df713: sub r11, rsi
    r11 = t353;

    // 0x1415df716: sub r11, r10
    r11 = t354;

    // 0x1415df719: add r10, rsi
    r10 = t355;

    // 0x1415df71c: add r15, rcx
    r15 = t356;

    // 0x1415df71f: add r15, rdx
    r15 = v18015;

    // 0x1415df722: sub rax, r10
    rax = t357;

    // 0x1415df725: add r15, r10
    r15 = t358;

    // 0x1415df728: imul r11, rbx
    r11 = v17999;

    // 0x1415df72c: sub rax, r11
    rax = t359;

    // 0x1415df72f: add r15, r11
    r15 = t360;

    // 0x1415df736: add r15, rax
    r15 = v18059;

    // 0x1415df740: mov r9, qword ptr [rbp - 0x2f8]
    r9 = v11016;

    // 0x1415df747: or r9, qword ptr [rbp - 0x310]
    r9 = v10800;

    // 0x1415df74e: mov r8, qword ptr [rbp - 0x388]
    r8 = v3129;

    // 0x1415df755: mov rsi, qword ptr [rbp - 0x28]
    rsi = v9182;

    // 0x1415df759: sub r8, rsi
    r8 = v18099;

    // 0x1415df75c: or rdi, qword ptr [rbp - 0x38]
    rdi = v13420;

    // 0x1415df760: mov rdx, qword ptr [rbp - 0x148]
    rdx = v2837;

    // 0x1415df76a: or r9, qword ptr [rbp - 0x308]
    r9 = v10920;

    // 0x1415df771: setne cl
    rcx = t361;

    // 0x1415df774: or cl, dl
    rcx = t361;

    // 0x1415df776: and cl, r14b
    rcx = t361;

    // 0x1415df77c: or rcx, rdi
    rcx = v18111;

    // 0x1415df77f: imul rcx, r8
    rcx = v18103;

    // 0x1415df783: add rcx, rsi
    rcx = v18159;

    // 0x1415df798: mov r8, qword ptr [rbp - 0x1a0]
    r8 = v3131;

    // 0x1415df79f: imul rdx, r8
    rdx = t362;

    // 0x1415df7a3: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v16752;

    // 0x1415df7aa: imul rsi, r8
    rsi = t363;

    // 0x1415df7b8: mov rax, rsi
    rax = v18194;

    // 0x1415df7bb: imul rax, rdi
    rax = t364;

    // 0x1415df7bf: add rax, rdx
    rax = t365;

    // 0x1415df7c2: imul rsi, rcx
    rsi = t366;

    // 0x1415df7c6: mov rcx, r8
    rcx = v18186;

    // 0x1415df7c9: sub rcx, qword ptr [rbp - 0x30]
    rcx = t367;

    // 0x1415df7d1: imul rdx, rcx
    rdx = t368;

    // 0x1415df7df: add rcx, rdx
    rcx = t369;

    // 0x1415df7e2: mov rdx, r8
    rdx = v18186;

    // 0x1415df7e5: imul rdx, rdi
    rdx = t370;

    // 0x1415df7e9: add rcx, rsi
    rcx = t371;

    // 0x1415df7ec: add rdx, rsi
    rdx = t372;

    // 0x1415df7ef: imul rcx, r13
    rcx = v18250;

    // 0x1415df7f3: add rax, rcx
    rax = t373;

    // 0x1415df7f6: sub rdx, rcx
    rdx = t374;

    // 0x1415df7f9: imul rdx, qword ptr [rbp - 0xf0]
    rdx = v18278;

    // 0x1415df801: add rdx, rax
    rdx = t375;

    // 0x1415df80b: mov rax, qword ptr [rbp - 0x328]
    rax = v5561;

    // 0x1415df828: mov r8, rax
    r8 = v18326;

    // 0x1415df82b: xor r8, rdi
    r8 = v18328;

    // 0x1415df832: mov rcx, r8
    rcx = v18339;

    // 0x1415df839: mov rdx, r8
    rdx = v18339;

    // 0x1415df840: shr rdx, cl
    rdx = v18354;

    // 0x1415df865: mov r8, rax
    r8 = v18326;

    // 0x1415df868: xor r8, rdi
    r8 = v18388;

    // 0x1415df86f: mov rcx, r8
    rcx = v18399;

    // 0x1415df876: mov r9, r8
    r9 = v18399;

    // 0x1415df8a1: mov r9, rax
    r9 = v18326;

    // 0x1415df8a4: xor r9, r8
    r9 = v18455;

    // 0x1415df8ab: mov rcx, r9
    rcx = v18466;

    // 0x1415df8b2: mov r10, r9
    r10 = v18466;

    // 0x1415df8dd: xor rax, r9
    rax = v18522;

    // 0x1415df8e4: mov rcx, rax
    rcx = v18531;

    // 0x1415df8eb: mov r10, rax
    r10 = v18531;

    // 0x1415df8f5: or r8, rdi
    r8 = v18448;

    // 0x1415df90f: or rax, r8
    rax = v18560;

    // 0x1415df91f: mov rbx, qword ptr [rbp - 0x320]
    rbx = v6505;

    // 0x1415df926: mov r8, rbx
    r8 = v18605;

    // 0x1415df929: xor r8, rdi
    r8 = v18603;

    // 0x1415df930: mov rcx, r8
    rcx = v18616;

    // 0x1415df937: mov rdx, r8
    rdx = v18616;

    // 0x1415df94b: mov r10, rbx
    r10 = v18605;

    // 0x1415df94e: xor r10, r9
    r10 = v18645;

    // 0x1415df955: mov rcx, r10
    rcx = v18656;

    // 0x1415df95c: mov r11, r10
    r11 = v18656;

    // 0x1415df98e: mov r9, rbx
    r9 = v18605;

    // 0x1415df991: xor r9, rdi
    r9 = v18723;

    // 0x1415df998: mov rcx, r9
    rcx = v18734;

    // 0x1415df99f: mov r10, r9
    r10 = v18734;

    // 0x1415df9c0: or rdi, r8
    rdi = v18716;

    // 0x1415df9cd: mov r10, rbx
    r10 = v18605;

    // 0x1415df9d0: xor r10, r8
    r10 = v18797;

    // 0x1415df9d7: mov rcx, r10
    rcx = v18808;

    // 0x1415df9de: mov r9, r10
    r9 = v18808;

    // 0x1415dfa03: or rcx, rdi
    rcx = v18790;

    // 0x1415dfa2d: mov rdx, rax
    rdx = v18922;

    // 0x1415dfa30: xor rdx, r9
    rdx = v18924;

    // 0x1415dfa37: mov rcx, rdx
    rcx = v18935;

    // 0x1415dfa3e: mov r8, rdx
    r8 = v18935;

    // 0x1415dfa55: mov r11, rax
    r11 = v18922;

    // 0x1415dfa58: xor r11, r10
    r11 = v18971;

    // 0x1415dfa5f: mov rcx, r11
    rcx = v18982;

    // 0x1415dfa66: mov rdx, r11
    rdx = v18982;

    // 0x1415dfa88: mov r10, rax
    r10 = v18922;

    // 0x1415dfa8b: xor r10, r9
    r10 = v19033;

    // 0x1415dfa92: mov rcx, r10
    rcx = v19044;

    // 0x1415dfa99: mov r11, r10
    r11 = v19044;

    // 0x1415dfac7: or r8, rcx
    r8 = v19075;

    // 0x1415dfad4: xor rax, r9
    rax = v19116;

    // 0x1415dfadb: mov rcx, rax
    rcx = v19125;

    // 0x1415dfae2: mov r10, rax
    r10 = v19125;

    // 0x1415dfb05: or rax, r8
    rax = v19109;

    // 0x1415dfb31: mov r10, rax
    r10 = v19230;

    // 0x1415dfb34: xor r10, r8
    r10 = v19232;

    // 0x1415dfb3b: mov rcx, r10
    rcx = v19243;

    // 0x1415dfb42: mov r9, r10
    r9 = v19243;

    // 0x1415dfb5f: mov r10, rax
    r10 = v19230;

    // 0x1415dfb62: xor r10, r8
    r10 = v19291;

    // 0x1415dfb69: mov rcx, r10
    rcx = v19302;

    // 0x1415dfb70: mov rdx, r10
    rdx = v19302;

    // 0x1415dfb9b: mov r10, rax
    r10 = v19230;

    // 0x1415dfb9e: xor r10, r9
    r10 = v19358;

    // 0x1415dfba5: mov rcx, r10
    rcx = v19369;

    // 0x1415dfbac: mov r11, r10
    r11 = v19369;

    // 0x1415dfbd7: xor rax, r10
    rax = v19425;

    // 0x1415dfbde: mov rcx, rax
    rcx = v19434;

    // 0x1415dfbe5: mov r11, rax
    r11 = v19434;

    // 0x1415dfbef: or r9, r8
    r9 = v19351;

    // 0x1415dfc0b: or rax, r9
    rax = v19463;

    // 0x1415dfc1d: mov rax, qword ptr [rbp - 0x330]
    rax = v7112;

    // 0x1415dfc3a: mov rdx, rax
    rdx = v19554;

    // 0x1415dfc3d: xor rdx, r9
    rdx = v19556;

    // 0x1415dfc44: mov rcx, rdx
    rcx = v19567;

    // 0x1415dfc4b: mov r8, rdx
    r8 = v19567;

    // 0x1415dfc62: mov r11, rax
    r11 = v19554;

    // 0x1415dfc65: xor r11, r10
    r11 = v19603;

    // 0x1415dfc6c: mov rcx, r11
    rcx = v19614;

    // 0x1415dfc73: mov rdx, r11
    rdx = v19614;

    // 0x1415dfc95: mov r10, rax
    r10 = v19554;

    // 0x1415dfc98: xor r10, r9
    r10 = v19665;

    // 0x1415dfc9f: mov rcx, r10
    rcx = v19676;

    // 0x1415dfca6: mov r11, r10
    r11 = v19676;

    // 0x1415dfcd4: or r9, rcx
    r9 = v19707;

    // 0x1415dfce1: xor rax, r8
    rax = v19748;

    // 0x1415dfce8: mov rcx, rax
    rcx = v19757;

    // 0x1415dfcef: mov r10, rax
    r10 = v19757;

    // 0x1415dfd13: or rax, r9
    rax = v19741;

    // 0x1415dfd3d: mov r10, rax
    r10 = v19861;

    // 0x1415dfd40: xor r10, r9
    r10 = v19863;

    // 0x1415dfd47: mov rcx, r10
    rcx = v19874;

    // 0x1415dfd4e: mov rdx, r10
    rdx = v19874;

    // 0x1415dfd6c: mov r9, rax
    r9 = v19861;

    // 0x1415dfd6f: xor r9, r8
    r9 = v19921;

    // 0x1415dfd76: mov rcx, r9
    rcx = v19932;

    // 0x1415dfd7d: mov r10, r9
    r10 = v19932;

    // 0x1415dfda8: mov r10, rax
    r10 = v19861;

    // 0x1415dfdab: xor r10, r9
    r10 = v19988;

    // 0x1415dfdb2: mov rcx, r10
    rcx = v19999;

    // 0x1415dfdb9: mov r11, r10
    r11 = v19999;

    // 0x1415dfde4: xor rax, r10
    rax = v20055;

    // 0x1415dfdeb: mov rcx, rax
    rcx = v20064;

    // 0x1415dfdf2: mov r11, rax
    r11 = v20064;

    // 0x1415dfdfc: or r9, r8
    r9 = v19981;

    // 0x1415dfe18: or rax, r9
    rax = v20093;

    // 0x1415dfe28: and rdi, rax
    rdi = v20143;

    // 0x1415dfe34: mov rax, qword ptr [rbp - 0x348]
    rax = v7470;

    // 0x1415dfe51: mov r10, rax
    r10 = v20191;

    // 0x1415dfe54: xor r10, r9
    r10 = v20193;

    // 0x1415dfe5b: mov rcx, r10
    rcx = v20204;

    // 0x1415dfe62: mov r8, r10
    r8 = v20204;

    // 0x1415dfe76: mov rbx, rax
    rbx = v20191;

    // 0x1415dfe79: xor rbx, r11
    rbx = v20233;

    // 0x1415dfe80: mov rcx, rbx
    rcx = v20244;

    // 0x1415dfe87: mov rdx, rbx
    rdx = v20244;

    // 0x1415dfeb9: mov r10, rax
    r10 = v20191;

    // 0x1415dfebc: xor r10, r8
    r10 = v20311;

    // 0x1415dfec3: mov rcx, r10
    rcx = v20322;

    // 0x1415dfeca: mov r11, r10
    r11 = v20322;

    // 0x1415dfeeb: or r8, r9
    r8 = v20304;

    // 0x1415dfef8: xor rax, r9
    rax = v20385;

    // 0x1415dfeff: mov rcx, rax
    rcx = v20394;

    // 0x1415dff06: mov r10, rax
    r10 = v20394;

    // 0x1415dff29: or rax, r8
    rax = v20378;

    // 0x1415dff39: and rdi, rax
    rdi = v20466;

    // 0x1415dff47: mov rdx, rdi
    rdx = v20492;

    // 0x1415dff5b: mov rsi, qword ptr [rbp - 0x390]
    rsi = v4927;

    // 0x1415dff62: mov r10, rsi
    r10 = v20512;

    // 0x1415dff65: xor r10, r9
    r10 = v20510;

    // 0x1415dff6c: mov rcx, r10
    rcx = v20523;

    // 0x1415dff73: mov r8, r10
    r8 = v20523;

    // 0x1415dff7d: mov r12, rax
    r12 = v20501;

    // 0x1415dff94: mov r10, rsi
    r10 = v20512;

    // 0x1415dff97: xor r10, r9
    r10 = v20573;

    // 0x1415dff9e: mov rcx, r10
    rcx = v20584;

    // 0x1415dffa5: mov rdi, r10
    rdi = v20584;

    // 0x1415dffc3: mov r11, rsi
    r11 = v20512;

    // 0x1415dffc6: xor r11, r10
    r11 = v20631;

    // 0x1415dffcd: mov rcx, r11
    rcx = v20642;

    // 0x1415dffd4: mov r9, r11
    r9 = v20642;

    // 0x1415dffff: xor rsi, r8
    rsi = v20698;

    // 0x1415e0006: mov rcx, rsi
    rcx = v20707;

    // 0x1415e000d: mov r10, rsi
    r10 = v20707;

    // 0x1415e0024: or rcx, r14
    rcx = v20673;

    // 0x1415e0048: and rdx, r13
    rdx = v20779;

    // 0x1415e0053: or rdi, rcx
    rdi = v20745;

    // 0x1415e0067: mov rcx, qword ptr [rbp - 0x378]
    rcx = v7627;

    // 0x1415e0085: mov r11, r8
    r11 = v20860;

    // 0x1415e0088: xor r11, r10
    r11 = v20862;

    // 0x1415e008f: mov rcx, r11
    rcx = v20873;

    // 0x1415e0096: mov r9, r11
    r9 = v20873;

    // 0x1415e00aa: mov r14, r8
    r14 = v20860;

    // 0x1415e00ad: xor r14, rbx
    r14 = v20902;

    // 0x1415e00b4: mov rcx, r14
    rcx = v20913;

    // 0x1415e00bb: mov r15, r14
    r15 = v20913;

    // 0x1415e00c2: shr r15, cl
    r15 = v20928;

    // 0x1415e00ed: mov rbx, r8
    rbx = v20860;

    // 0x1415e00f0: xor rbx, r10
    rbx = v20980;

    // 0x1415e00f7: mov rcx, rbx
    rcx = v20991;

    // 0x1415e00fe: mov r14, rbx
    r14 = v20991;

    // 0x1415e011f: or r10, r11
    r10 = v20973;

    // 0x1415e012c: xor r8, r11
    r8 = v21054;

    // 0x1415e0133: mov rcx, r8
    rcx = v21063;

    // 0x1415e013a: mov rbx, r8
    rbx = v21063;

    // 0x1415e015d: or rcx, r10
    rcx = v21047;

    // 0x1415e0186: mov r11, r8
    r11 = v21159;

    // 0x1415e0189: xor r11, r10
    r11 = v21161;

    // 0x1415e0190: mov rcx, r11
    rcx = v21172;

    // 0x1415e0197: mov r9, r11
    r9 = v21172;

    // 0x1415e01b7: mov rbx, r8
    rbx = v21159;

    // 0x1415e01ba: xor rbx, r10
    rbx = v21227;

    // 0x1415e01c1: mov rcx, rbx
    rcx = v21238;

    // 0x1415e01c8: mov r11, rbx
    r11 = v21238;

    // 0x1415e01e6: mov r14, r8
    r14 = v21159;

    // 0x1415e01e9: xor r14, rbx
    r14 = v21285;

    // 0x1415e01f0: mov rcx, r14
    rcx = v21296;

    // 0x1415e01f7: mov r10, r14
    r10 = v21296;

    // 0x1415e0222: xor r8, r11
    r8 = v21352;

    // 0x1415e0229: mov rcx, r8
    rcx = v21361;

    // 0x1415e0230: mov rbx, r8
    rbx = v21361;

    // 0x1415e0247: or rcx, r15
    rcx = v21327;

    // 0x1415e0263: or r8, rcx
    r8 = v21399;

    // 0x1415e0291: mov r11, r8
    r11 = v21488;

    // 0x1415e0294: xor r11, r10
    r11 = v21490;

    // 0x1415e029b: mov rcx, r11
    rcx = v21501;

    // 0x1415e02a2: mov r9, r11
    r9 = v21501;

    // 0x1415e02b6: mov r14, r8
    r14 = v21488;

    // 0x1415e02b9: xor r14, rbx
    r14 = v21530;

    // 0x1415e02c0: mov rcx, r14
    rcx = v21541;

    // 0x1415e02c7: mov r15, r14
    r15 = v21541;

    // 0x1415e02f9: mov rbx, r8
    rbx = v21488;

    // 0x1415e02fc: xor rbx, r10
    rbx = v21608;

    // 0x1415e0303: mov rcx, rbx
    rcx = v21619;

    // 0x1415e030a: mov r14, rbx
    r14 = v21619;

    // 0x1415e032b: or r10, r11
    r10 = v21601;

    // 0x1415e0338: xor r8, r11
    r8 = v21682;

    // 0x1415e033f: mov rcx, r8
    rcx = v21691;

    // 0x1415e0346: mov rbx, r8
    rbx = v21691;

    // 0x1415e036a: or rcx, r10
    rcx = v21675;

    // 0x1415e038b: mov rsi, qword ptr [rbp - 0x3a8]
    rsi = v3760;

    // 0x1415e0392: mov r11, rsi
    r11 = v21794;

    // 0x1415e0395: xor r11, r10
    r11 = v21792;

    // 0x1415e039c: mov rcx, r11
    rcx = v21805;

    // 0x1415e03a3: mov r9, r11
    r9 = v21805;

    // 0x1415e03b7: mov r14, rsi
    r14 = v21794;

    // 0x1415e03ba: xor r14, rbx
    r14 = v21834;

    // 0x1415e03c1: mov rcx, r14
    rcx = v21845;

    // 0x1415e03c8: mov r8, r14
    r8 = v21845;

    // 0x1415e03fa: mov r11, rsi
    r11 = v21794;

    // 0x1415e03fd: xor r11, r9
    r11 = v21912;

    // 0x1415e0404: mov rcx, r11
    rcx = v21923;

    // 0x1415e040b: mov rbx, r11
    rbx = v21923;

    // 0x1415e042c: or r9, r10
    r9 = v21905;

    // 0x1415e0439: xor rsi, r10
    rsi = v21986;

    // 0x1415e0440: mov rcx, rsi
    rcx = v21995;

    // 0x1415e0447: mov r11, rsi
    r11 = v21995;

    // 0x1415e046b: or rcx, r9
    rcx = v21979;

    // 0x1415e04a5: mov rbx, rdi
    rbx = v22115;

    // 0x1415e04a8: xor rbx, r11
    rbx = v22117;

    // 0x1415e04af: mov rcx, rbx
    rcx = v22128;

    // 0x1415e04b6: mov r10, rbx
    r10 = v22128;

    // 0x1415e04ca: mov r15, rdi
    r15 = v22115;

    // 0x1415e04cd: xor r15, r14
    r15 = v22157;

    // 0x1415e04d4: mov rcx, r15
    rcx = v22168;

    // 0x1415e04db: mov r9, r15
    r9 = v22168;

    // 0x1415e050d: mov rbx, rdi
    rbx = v22115;

    // 0x1415e0510: xor rbx, r10
    rbx = v22235;

    // 0x1415e0517: mov rcx, rbx
    rcx = v22246;

    // 0x1415e051e: mov r14, rbx
    r14 = v22246;

    // 0x1415e053f: or r10, r11
    r10 = v22228;

    // 0x1415e054c: xor rdi, r11
    rdi = v22309;

    // 0x1415e0553: mov rcx, rdi
    rcx = v22318;

    // 0x1415e055a: mov rbx, rdi
    rbx = v22318;

    // 0x1415e057e: or rcx, r10
    rcx = v22302;

    // 0x1415e058f: and rdi, r8
    rdi = v22390;

    // 0x1415e05b9: mov rbx, r8
    rbx = v22438;

    // 0x1415e05bc: xor rbx, r11
    rbx = v22440;

    // 0x1415e05c3: mov rcx, rbx
    rcx = v22451;

    // 0x1415e05ca: mov r10, rbx
    r10 = v22451;

    // 0x1415e05de: mov r15, r8
    r15 = v22438;

    // 0x1415e05e1: xor r15, r14
    r15 = v22480;

    // 0x1415e05e8: mov rcx, r15
    rcx = v22491;

    // 0x1415e05ef: mov r9, r15
    r9 = v22491;

    // 0x1415e0621: mov rbx, r8
    rbx = v22438;

    // 0x1415e0624: xor rbx, r10
    rbx = v22558;

    // 0x1415e062b: mov rcx, rbx
    rcx = v22569;

    // 0x1415e0632: mov r14, rbx
    r14 = v22569;

    // 0x1415e0653: or r10, r11
    r10 = v22551;

    // 0x1415e0660: xor r8, r11
    r8 = v22632;

    // 0x1415e0667: mov rcx, r8
    rcx = v22641;

    // 0x1415e066e: mov rbx, r8
    rbx = v22641;

    // 0x1415e0675: shr rbx, cl
    rbx = v22656;

    // 0x1415e0692: or rcx, r10
    rcx = v22625;

    // 0x1415e06a3: and r9, rdi
    r9 = v22713;

    // 0x1415e06af: or r9, rcx
    r9 = 0xffffffffffffffff;

    // 0x1415e06b2: mov rcx, r9
    rcx = v22739;

    // 0x1415e06b5: and rcx, r13
    rcx = v20779;

    // 0x1415e06c2: seta r10b
    r10 = 0x1;

    // 0x1415e06c6: and rax, r13
    rax = v20554;

    // 0x1415e06cf: seta r11b
    r11 = 0x1;

    // 0x1415e06da: mov r8, rcx
    r8 = v22809;

    // 0x1415e06dd: mov r15, rcx
    r15 = v22809;

    // 0x1415e0707: mov r12, rdx
    r12 = v22863;

    // 0x1415e070a: xor r12, rdi
    r12 = v22865;

    // 0x1415e0711: mov rcx, r12
    rcx = v22876;

    // 0x1415e0718: mov rbx, r12
    rbx = v22876;

    // 0x1415e0729: mov r12, rdx
    r12 = v22863;

    // 0x1415e0736: xor r12, rax
    r12 = v22918;

    // 0x1415e073d: mov rcx, r12
    rcx = v22927;

    // 0x1415e0744: mov rdi, r12
    rdi = v22927;

    // 0x1415e0762: mov rax, rdx
    rax = v22863;

    // 0x1415e0765: xor rax, r13
    rax = v22974;

    // 0x1415e076c: mov rcx, rax
    rcx = v22985;

    // 0x1415e0773: mov r12, rax
    r12 = v22985;

    // 0x1415e079e: xor rdx, rax
    rdx = v23041;

    // 0x1415e07a5: mov rcx, rdx
    rcx = v23050;

    // 0x1415e07ac: mov rbx, rdx
    rbx = v23050;

    // 0x1415e07c3: or rcx, rsi
    rcx = v23016;

    // 0x1415e07e7: and r8, rdx
    r8 = v23122;

    // 0x1415e07ea: shr r15, 0xb
    r15 = 0x1fffffffffffff;

    // 0x1415e07f3: or rax, rcx
    rax = v23088;

    // 0x1415e0803: sub eax, edx
    rax = 0xffffffff;

    // 0x1415e0805: mov rcx, qword ptr [rbp - 0x398]
    rcx = v5711;

    // 0x1415e0822: mov r13, rbx
    r13 = v23203;

    // 0x1415e0825: xor r13, r12
    r13 = v23205;

    // 0x1415e0828: imul r13, r12
    r13 = 0x39930af6781f9c11;

    // 0x1415e082c: mov rcx, r13
    rcx = v23216;

    // 0x1415e0833: mov r14, r13
    r14 = v23216;

    // 0x1415e0847: mov rsi, rbx
    rsi = v23203;

    // 0x1415e084a: xor rsi, rdx
    rsi = v23245;

    // 0x1415e0851: mov rcx, rsi
    rcx = v23256;

    // 0x1415e0858: mov rdi, rsi
    rdi = v23256;

    // 0x1415e086c: imul rdi, rdx
    rdi = 0xa0f0e4c5b063beb2;

    // 0x1415e088a: mov r14, rbx
    r14 = v23203;

    // 0x1415e088d: xor r14, rsi
    r14 = v23323;

    // 0x1415e0894: mov rcx, r14
    rcx = v23334;

    // 0x1415e089b: mov r12, r14
    r12 = v23334;

    // 0x1415e08ac: xor r12, rdi
    r12 = 0xd92b87cc19b49895;

    // 0x1415e08bc: or r14, rdx
    r14 = v23316;

    // 0x1415e08c9: xor rbx, rdx
    rbx = v23397;

    // 0x1415e08cc: imul rbx, rdx
    rbx = 0xb045f4d37c65da69;

    // 0x1415e08d0: mov rcx, rbx
    rcx = v23406;

    // 0x1415e08d7: mov rsi, rbx
    rsi = v23406;

    // 0x1415e08e8: xor rsi, rdi
    rsi = 0x9b709ed9153366c7;

    // 0x1415e08f5: xor rcx, rsi
    rcx = 0x0;

    // 0x1415e08f8: xor edx, edx
    rdx = 0x0;

    // 0x1403d7c04: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x7c;
    *(uint64_t*)0x7fff001fee38 = 0x1403d7c09;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t376;
    *(uint8_t*)0x7fff001fee4e = t377;
    *(uint8_t*)0x7fff001fee4d = t378;
    *(uint8_t*)0x7fff001fee4c = t379;
    *(uint8_t*)0x7fff001fee4b = t380;
    *(uint8_t*)0x7fff001fee4a = t381;
    *(uint8_t*)0x7fff001fee49 = t382;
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
    *(uint8_t*)0x7fff001fee77 = t383;
    *(uint8_t*)0x7fff001fee76 = t384;
    *(uint8_t*)0x7fff001fee75 = t385;
    *(uint8_t*)0x7fff001fee74 = t386;
    *(uint8_t*)0x7fff001fee73 = t387;
    *(uint8_t*)0x7fff001fee72 = t388;
    *(uint8_t*)0x7fff001fee71 = t389;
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
    *(uint8_t*)0x7fff001fee97 = t390;
    *(uint8_t*)0x7fff001fee96 = t391;
    *(uint8_t*)0x7fff001fee95 = t392;
    *(uint8_t*)0x7fff001fee94 = t393;
    *(uint8_t*)0x7fff001fee93 = t394;
    *(uint8_t*)0x7fff001fee92 = t395;
    *(uint8_t*)0x7fff001fee91 = t396;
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
    *(uint8_t*)0x7fff001feecf = t397;
    *(uint8_t*)0x7fff001feece = t398;
    *(uint8_t*)0x7fff001feecd = t399;
    *(uint8_t*)0x7fff001feecc = t400;
    *(uint8_t*)0x7fff001feecb = t401;
    *(uint8_t*)0x7fff001feeca = t402;
    *(uint8_t*)0x7fff001feec9 = t403;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t404;
    *(uint8_t*)0x7fff001fee26 = t405;
    *(uint8_t*)0x7fff001fee25 = t406;
    *(uint8_t*)0x7fff001fee24 = t407;
    *(uint8_t*)0x7fff001fee23 = t408;
    *(uint8_t*)0x7fff001fee22 = t409;
    *(uint8_t*)0x7fff001fee21 = t410;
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
    *(uint8_t*)0x7fff001fef2f = t411;
    *(uint8_t*)0x7fff001fef2e = t412;
    *(uint8_t*)0x7fff001fef2d = t413;
    *(uint8_t*)0x7fff001fef2c = t414;
    *(uint8_t*)0x7fff001fef2b = t415;
    *(uint8_t*)0x7fff001fef2a = t416;
    *(uint8_t*)0x7fff001fef29 = t417;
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
    *(uint8_t*)0x7fff001fef3f = t418;
    *(uint8_t*)0x7fff001fef3e = t419;
    *(uint8_t*)0x7fff001fef3d = t420;
    *(uint8_t*)0x7fff001fef3c = t421;
    *(uint8_t*)0x7fff001fef3b = t422;
    *(uint8_t*)0x7fff001fef3a = t423;
    *(uint8_t*)0x7fff001fef39 = t424;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t425;
    *(uint8_t*)0x7fff001fef46 = t426;
    *(uint8_t*)0x7fff001fef45 = t427;
    *(uint8_t*)0x7fff001fef44 = t428;
    *(uint8_t*)0x7fff001fef43 = t429;
    *(uint8_t*)0x7fff001fef42 = t430;
    *(uint8_t*)0x7fff001fef41 = t431;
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
    *(uint8_t*)0x7fff001fef67 = t432;
    *(uint8_t*)0x7fff001fef66 = t433;
    *(uint8_t*)0x7fff001fef65 = t434;
    *(uint8_t*)0x7fff001fef64 = t435;
    *(uint8_t*)0x7fff001fef63 = t436;
    *(uint8_t*)0x7fff001fef62 = t437;
    *(uint8_t*)0x7fff001fef61 = t438;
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
    *(uint8_t*)0x7fff001fef97 = t439;
    *(uint8_t*)0x7fff001fef96 = t440;
    *(uint8_t*)0x7fff001fef95 = t441;
    *(uint8_t*)0x7fff001fef94 = t442;
    *(uint8_t*)0x7fff001fef93 = t443;
    *(uint8_t*)0x7fff001fef92 = t444;
    *(uint8_t*)0x7fff001fef91 = t445;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t446;
    *(uint8_t*)0x7fff001fef9e = t447;
    *(uint8_t*)0x7fff001fef9d = t448;
    *(uint8_t*)0x7fff001fef9c = t449;
    *(uint8_t*)0x7fff001fef9b = t450;
    *(uint8_t*)0x7fff001fef9a = t451;
    *(uint8_t*)0x7fff001fef99 = t452;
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
    *(uint8_t*)0x7fff001fefb7 = t453;
    *(uint8_t*)0x7fff001fefb6 = t454;
    *(uint8_t*)0x7fff001fefb5 = t455;
    *(uint8_t*)0x7fff001fefb4 = t456;
    *(uint8_t*)0x7fff001fefb3 = t457;
    *(uint8_t*)0x7fff001fefb2 = t458;
    *(uint8_t*)0x7fff001fefb1 = t459;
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

    // 0x1403d7c13: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142335700: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x3b;
    *(uint8_t*)0x7fff001fee46 = 0xdb;
    *(uint8_t*)0x7fff001fee45 = 0xe0;
    *(uint8_t*)0x7fff001fee44 = 0x24;
    *(uint8_t*)0x7fff001fee43 = 0x46;
    *(uint8_t*)0x7fff001fee42 = 0xbc;
    *(uint8_t*)0x7fff001fee41 = 0x77;
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142335711: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xc3;
    *(uint8_t*)0x7fff001fefde = 0x4;
    *(uint8_t*)0x7fff001fefdd = 0xe4;
    *(uint8_t*)0x7fff001fefdc = 0x4d;
    *(uint8_t*)0x7fff001fefdb = 0x90;
    *(uint8_t*)0x7fff001fefda = 0x93;
    *(uint8_t*)0x7fff001fefd9 = 0x4a;
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1415dc972: push rbp
    *(uint8_t*)0x7fff001fee37 = t432;
    *(uint8_t*)0x7fff001fee36 = t433;
    *(uint8_t*)0x7fff001fee35 = t434;
    *(uint8_t*)0x7fff001fee34 = t435;
    *(uint8_t*)0x7fff001fee33 = t436;
    *(uint8_t*)0x7fff001fee32 = t437;
    *(uint8_t*)0x7fff001fee31 = t438;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1415dc981: mov qword ptr [rbp - 0x260], rax
    *(uint8_t*)0x7fff001febd7 = 0x3b;
    *(uint8_t*)0x7fff001febd6 = 0xdb;
    *(uint8_t*)0x7fff001febd5 = 0xe0;
    *(uint8_t*)0x7fff001febd4 = 0x24;
    *(uint8_t*)0x7fff001febd3 = 0x46;
    *(uint8_t*)0x7fff001febd2 = 0xbc;
    *(uint8_t*)0x7fff001febd1 = 0x77;
    *(uint64_t*)0x7fff001febd0 = v2792;

    // 0x1415dc98d: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t460;
    *(uint8_t*)0x7fff001feda6 = t461;
    *(uint8_t*)0x7fff001feda5 = t462;
    *(uint8_t*)0x7fff001feda4 = t463;
    *(uint8_t*)0x7fff001feda3 = t464;
    *(uint8_t*)0x7fff001feda2 = t465;
    *(uint8_t*)0x7fff001feda1 = t466;
    *(uint64_t*)0x7fff001feda0 = v2805;

    // 0x1415dc9a8: cmp r10, rax
    *(bytes<0>*)<sym> = 0x889b2fb6580039d;

    // 0x1415dc9ae: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v2837;

    // 0x1415dc9c1: cmp r10, rax
    *(bytes<0>*)<sym> = 0x889b2fb6580039e;

    // 0x1415dc9c7: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v2867;

    // 0x1415dc9df: cmp r10, rax
    *(bytes<0>*)<sym> = 0x2cd79869e749d200;

    // 0x1415dca17: mov qword ptr [rbp - 0x138], rdx
    *(uint64_t*)0x7fff001fecf8 = v2942;

    // 0x1415dca25: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v2901;

    // 0x1415dca2c: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v2880;

    // 0x1415dca38: mov qword ptr [rbp - 0x130], rdx
    *(uint64_t*)0x7fff001fed00 = v2999;

    // 0x1415dca44: mov qword ptr [rbp - 0xe0], rdx
    *(uint64_t*)0x7fff001fed50 = v3012;

    // 0x1415dca50: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t467;
    *(uint8_t*)0x7fff001fedd6 = t468;
    *(uint8_t*)0x7fff001fedd5 = t469;
    *(uint8_t*)0x7fff001fedd4 = t470;
    *(uint8_t*)0x7fff001fedd3 = t471;
    *(uint8_t*)0x7fff001fedd2 = t472;
    *(uint8_t*)0x7fff001fedd1 = t473;
    *(uint64_t*)0x7fff001fedd0 = v3025;

    // 0x1415dca5c: mov qword ptr [rbp - 0x360], rdx
    *(uint8_t*)0x7fff001fead7 = 0x0;
    *(uint8_t*)0x7fff001fead6 = 0x0;
    *(uint8_t*)0x7fff001fead5 = 0x0;
    *(uint8_t*)0x7fff001fead4 = 0x0;
    *(uint8_t*)0x7fff001fead3 = 0x0;
    *(uint8_t*)0x7fff001fead2 = 0x0;
    *(uint8_t*)0x7fff001fead1 = 0x0;
    *(uint64_t*)0x7fff001fead0 = v3038;

    // 0x1415dca6b: mov qword ptr [rbp - 0x358], rdx
    *(uint8_t*)0x7fff001feadf = 0x0;
    *(uint8_t*)0x7fff001feade = 0x0;
    *(uint8_t*)0x7fff001feadd = 0x0;
    *(uint8_t*)0x7fff001feadc = 0x0;
    *(uint8_t*)0x7fff001feadb = 0x0;
    *(uint8_t*)0x7fff001feada = 0x0;
    *(uint8_t*)0x7fff001fead9 = 0x0;
    *(uint64_t*)0x7fff001fead8 = v3051;

    // 0x1415dca7a: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x1;
    *(uint8_t*)0x7fff001fec8b = 0x40;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x3d;
    *(uint64_t*)0x7fff001fec88 = v3064;

    // 0x1415dca89: mov qword ptr [rbp - 0x370], rdx
    *(uint8_t*)0x7fff001feac7 = 0x0;
    *(uint8_t*)0x7fff001feac6 = 0x0;
    *(uint8_t*)0x7fff001feac5 = 0x0;
    *(uint8_t*)0x7fff001feac4 = 0x0;
    *(uint8_t*)0x7fff001feac3 = 0x0;
    *(uint8_t*)0x7fff001feac2 = 0x0;
    *(uint8_t*)0x7fff001feac1 = 0x0;
    *(uint64_t*)0x7fff001feac0 = v3077;

    // 0x1415dca98: mov qword ptr [rbp - 0x368], rdx
    *(uint8_t*)0x7fff001feacf = 0x0;
    *(uint8_t*)0x7fff001feace = 0x0;
    *(uint8_t*)0x7fff001feacd = 0x0;
    *(uint8_t*)0x7fff001feacc = 0x0;
    *(uint8_t*)0x7fff001feacb = 0x0;
    *(uint8_t*)0x7fff001feaca = 0x0;
    *(uint8_t*)0x7fff001feac9 = 0x0;
    *(uint64_t*)0x7fff001feac8 = v3090;

    // 0x1415dcaa7: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v3103;

    // 0x1415dcab6: mov qword ptr [rbp - 0x240], rdx
    *(uint8_t*)0x7fff001febf7 = t474;
    *(uint8_t*)0x7fff001febf6 = t475;
    *(uint8_t*)0x7fff001febf5 = t476;
    *(uint8_t*)0x7fff001febf4 = t477;
    *(uint8_t*)0x7fff001febf3 = t478;
    *(uint8_t*)0x7fff001febf2 = t479;
    *(uint8_t*)0x7fff001febf1 = t480;
    *(uint64_t*)0x7fff001febf0 = v3116;

    // 0x1415dcacd: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = t481;
    *(uint8_t*)0x7fff001fec96 = t482;
    *(uint8_t*)0x7fff001fec95 = t483;
    *(uint8_t*)0x7fff001fec94 = t484;
    *(uint8_t*)0x7fff001fec93 = t485;
    *(uint8_t*)0x7fff001fec92 = t486;
    *(uint8_t*)0x7fff001fec91 = t487;
    *(uint64_t*)0x7fff001fec90 = v3131;

    // 0x1415dcadc: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t488;
    *(uint8_t*)0x7fff001fed5e = t489;
    *(uint8_t*)0x7fff001fed5d = t490;
    *(uint8_t*)0x7fff001fed5c = t491;
    *(uint8_t*)0x7fff001fed5b = t492;
    *(uint8_t*)0x7fff001fed5a = t493;
    *(uint8_t*)0x7fff001fed59 = t494;
    *(uint64_t*)0x7fff001fed58 = v3144;

    // 0x1415dcaeb: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3157;

    // 0x1415dcafa: mov qword ptr [rbp - 0x250], rdx
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v3170;

    // 0x1415dcb09: mov qword ptr [rbp - 0x258], rdx
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v3183;

    // 0x1415dcb18: mov qword ptr [rbp - 0x3b0], rdx
    *(uint8_t*)0x7fff001fea87 = 0x0;
    *(uint8_t*)0x7fff001fea86 = 0x0;
    *(uint8_t*)0x7fff001fea85 = 0x0;
    *(uint8_t*)0x7fff001fea84 = 0x0;
    *(uint8_t*)0x7fff001fea83 = 0x0;
    *(uint8_t*)0x7fff001fea82 = 0x0;
    *(uint8_t*)0x7fff001fea81 = 0x0;
    *(uint64_t*)0x7fff001fea80 = v3196;

    // 0x1415dcb65: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v3264;

    // 0x1415dcb79: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v2818;

    // 0x1415dcba7: mov dword ptr [rbp - 0x18], ecx
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x1415dcbe0: lea edi, [r8 + 6]
    *(bytes<0>*)<sym> = t495;

    // 0x1415dcbe9: and edi, eax
    *(bytes<0>*)<sym> = t496;

    // 0x1415dcbee: mov qword ptr [rbp - 0x388], r8
    *(uint8_t*)0x7fff001feaaf = t497;
    *(uint8_t*)0x7fff001feaae = t498;
    *(uint8_t*)0x7fff001feaad = t499;
    *(uint8_t*)0x7fff001feaac = t500;
    *(uint8_t*)0x7fff001feaab = t501;
    *(uint8_t*)0x7fff001feaaa = t502;
    *(uint8_t*)0x7fff001feaa9 = t503;
    *(uint64_t*)0x7fff001feaa8 = v3129;

    // 0x1415dcbfb: cmp edi, 6
    *(bytes<0>*)<sym> = t504;

    // 0x1415dcc01: add eax, ecx
    *(bytes<0>*)<sym> = t505;

    // 0x1415dcc16: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = t506;

    // 0x1415dcc1f: and esi, ecx
    *(bytes<0>*)<sym> = t507;

    // 0x1415dcc21: add esi, edx
    *(bytes<0>*)<sym> = t508;

    // 0x1415dcc37: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t509;
    *(uint8_t*)0x7fff001fee16 = t510;
    *(uint8_t*)0x7fff001fee15 = t511;
    *(uint8_t*)0x7fff001fee14 = t512;
    *(uint8_t*)0x7fff001fee13 = t513;
    *(uint8_t*)0x7fff001fee12 = t514;
    *(uint8_t*)0x7fff001fee11 = t515;
    *(uint64_t*)0x7fff001fee10 = v3532;

    // 0x1415dcc4f: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t516;
    *(uint8_t*)0x7fff001fedfe = t517;
    *(uint8_t*)0x7fff001fedfd = t518;
    *(uint8_t*)0x7fff001fedfc = t519;
    *(uint8_t*)0x7fff001fedfb = t520;
    *(uint8_t*)0x7fff001fedfa = t521;
    *(uint8_t*)0x7fff001fedf9 = t522;
    *(uint64_t*)0x7fff001fedf8 = v3556;

    // 0x1415dcc84: cmp sil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1415dcc8f: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415dccb8: mov qword ptr [rbp - 0x3a8], rcx
    *(uint8_t*)0x7fff001fea8f = 0x0;
    *(uint8_t*)0x7fff001fea8e = 0x0;
    *(uint8_t*)0x7fff001fea8d = 0x0;
    *(uint8_t*)0x7fff001fea8c = 0x0;
    *(uint8_t*)0x7fff001fea8b = 0x0;
    *(uint8_t*)0x7fff001fea8a = 0x0;
    *(uint8_t*)0x7fff001fea89 = 0x0;
    *(uint64_t*)0x7fff001fea88 = v3760;

    // 0x1415dccce: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1415dccd9: mov dword ptr [rbp - 0x218], esi
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint8_t*)0x7fff001fec18 = 0x0;
    *(uint32_t*)0x7fff001fec18 = 0x0;

    // 0x1415dccdf: cmp sil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415dcce8: mov dword ptr [rbp - 0x214], eax
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint32_t*)0x7fff001fec1c = 0x0;

    // 0x1415dcd44: mov dword ptr [rbp - 0x1f0], edi
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint8_t*)0x7fff001fec40 = 0x0;
    *(uint32_t*)0x7fff001fec40 = 0x0;

    // 0x1415dcd4a: cmp dil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415dcd50: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1415dcd5b: mov dword ptr [rbp - 0x1ec], eax
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint32_t*)0x7fff001fec44 = 0x0;

    // 0x1415dcdae: mov dword ptr [rbp - 0x220], ebx
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint8_t*)0x7fff001fec10 = 0x0;
    *(uint32_t*)0x7fff001fec10 = 0x0;

    // 0x1415dcdb4: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415dcdb9: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1415dcdc4: mov dword ptr [rbp - 0x21c], eax
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint32_t*)0x7fff001fec14 = 0x0;

    // 0x1415dce49: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v4385;

    // 0x1415dce5a: mov qword ptr [rbp - 0x140], r8
    *(uint64_t*)0x7fff001fecf0 = v4262;

    // 0x1415dce86: mov qword ptr [rbp - 0x150], rdi
    *(uint64_t*)0x7fff001fece0 = v4358;

    // 0x1415dce9f: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v4494;

    // 0x1415dceea: mov qword ptr [rbp - 0xf0], rdx
    *(uint64_t*)0x7fff001fed40 = v4588;

    // 0x1415dcef9: mov dword ptr [rbp - 0x68], edx
    *(uint32_t*)0x7fff001fedc8 = 0x1;

    // 0x1415dcf03: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v4626;

    // 0x1415dcf1a: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v4664;

    // 0x1415dcf37: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v2673;

    // 0x1415dcf56: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4756;

    // 0x1415dcf5a: cmp bl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1415dcf6c: cmp r11b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415dcf84: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v4736;

    // 0x1415dcfb6: mov qword ptr [rbp - 0x390], r9
    *(uint8_t*)0x7fff001feaa7 = 0x0;
    *(uint8_t*)0x7fff001feaa6 = 0x0;
    *(uint8_t*)0x7fff001feaa5 = 0x0;
    *(uint8_t*)0x7fff001feaa4 = 0x0;
    *(uint8_t*)0x7fff001feaa3 = 0x0;
    *(uint8_t*)0x7fff001feaa2 = 0x0;
    *(uint8_t*)0x7fff001feaa1 = 0x0;
    *(uint64_t*)0x7fff001feaa0 = v4927;

    // 0x1415dcfdc: cmp r8b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1415dcfea: mov dword ptr [rbp - 0x1f8], ecx
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint8_t*)0x7fff001fec38 = 0x0;
    *(uint32_t*)0x7fff001fec38 = 0x0;

    // 0x1415dcff0: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415dcffa: mov dword ptr [rbp - 0x1f4], eax
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint32_t*)0x7fff001fec3c = 0x0;

    // 0x1415dd02f: cmp r11b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1415dd03e: mov dword ptr [rbp - 0x210], r8d
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint8_t*)0x7fff001fec20 = 0x0;
    *(uint32_t*)0x7fff001fec20 = 0x0;

    // 0x1415dd045: cmp r8b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415dd050: mov dword ptr [rbp - 0x20c], eax
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint32_t*)0x7fff001fec24 = 0x0;

    // 0x1415dd0a9: mov dword ptr [rbp - 0x208], r11d
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint8_t*)0x7fff001fec28 = 0x0;
    *(uint32_t*)0x7fff001fec28 = 0x0;

    // 0x1415dd0b0: cmp r11b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415dd0b7: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1415dd0c4: mov dword ptr [rbp - 0x204], eax
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint32_t*)0x7fff001fec2c = 0x0;

    // 0x1415dd103: mov dword ptr [rbp - 0x80], r9d
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x1415dd115: mov dword ptr [rbp - 0x78], r11d
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x1415dd120: cmp r8b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1415dd12e: mov qword ptr [rbp - 0x338], rcx
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x0;
    *(uint8_t*)0x7fff001feafc = 0x0;
    *(uint8_t*)0x7fff001feafb = 0x0;
    *(uint8_t*)0x7fff001feafa = 0x0;
    *(uint8_t*)0x7fff001feaf9 = 0x0;
    *(uint64_t*)0x7fff001feaf8 = v5527;

    // 0x1415dd135: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415dd13f: mov qword ptr [rbp - 0x328], rax
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x0;
    *(uint8_t*)0x7fff001feb0c = 0x0;
    *(uint8_t*)0x7fff001feb0b = 0x0;
    *(uint8_t*)0x7fff001feb0a = 0x0;
    *(uint8_t*)0x7fff001feb09 = 0x0;
    *(uint64_t*)0x7fff001feb08 = v5561;

    // 0x1415dd189: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1415dd197: mov qword ptr [rbp - 0x3a0], r8
    *(uint8_t*)0x7fff001fea97 = 0x0;
    *(uint8_t*)0x7fff001fea96 = 0x0;
    *(uint8_t*)0x7fff001fea95 = 0x0;
    *(uint8_t*)0x7fff001fea94 = 0x0;
    *(uint8_t*)0x7fff001fea93 = 0x0;
    *(uint8_t*)0x7fff001fea92 = 0x0;
    *(uint8_t*)0x7fff001fea91 = 0x0;
    *(uint64_t*)0x7fff001fea90 = v5677;

    // 0x1415dd19e: cmp r8b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415dd1a9: mov qword ptr [rbp - 0x398], rax
    *(uint8_t*)0x7fff001fea9f = 0x0;
    *(uint8_t*)0x7fff001fea9e = 0x0;
    *(uint8_t*)0x7fff001fea9d = 0x0;
    *(uint8_t*)0x7fff001fea9c = 0x0;
    *(uint8_t*)0x7fff001fea9b = 0x0;
    *(uint8_t*)0x7fff001fea9a = 0x0;
    *(uint8_t*)0x7fff001fea99 = 0x0;
    *(uint64_t*)0x7fff001fea98 = v5711;

    // 0x1415dd213: mov qword ptr [rbp - 0x128], r8
    *(uint64_t*)0x7fff001fed08 = v5848;

    // 0x1415dd21a: cmp r8b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415dd220: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1415dd22b: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v5906;

    // 0x1415dd27e: mov qword ptr [rbp - 0x188], r8
    *(uint64_t*)0x7fff001feca8 = v6018;

    // 0x1415dd285: cmp r8b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415dd28b: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1415dd295: mov qword ptr [rbp - 0x180], rax
    *(uint64_t*)0x7fff001fecb0 = v6076;

    // 0x1415dd2c0: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v6105;

    // 0x1415dd305: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v6210;

    // 0x1415dd31f: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415dd325: mov qword ptr [rbp - 0x2e8], rcx
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint64_t*)0x7fff001feb48 = v6260;

    // 0x1415dd334: mov dword ptr [rbp - 0xa8], ecx
    *(uint32_t*)0x7fff001fed88 = 0x1;

    // 0x1415dd33f: mov qword ptr [rbp - 0x70], r14
    *(uint64_t*)0x7fff001fedc0 = v3575;

    // 0x1415dd384: cmp r8b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1415dd392: cmp dl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415dd3bf: mov qword ptr [rbp - 0x320], r9
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x0;
    *(uint8_t*)0x7fff001feb14 = 0x0;
    *(uint8_t*)0x7fff001feb13 = 0x0;
    *(uint8_t*)0x7fff001feb12 = 0x0;
    *(uint8_t*)0x7fff001feb11 = 0x0;
    *(uint64_t*)0x7fff001feb10 = v6505;

    // 0x1415dd3c9: cmp sil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1415dd3d7: mov dword ptr [rbp - 0x200], r8d
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint8_t*)0x7fff001fec30 = 0x0;
    *(uint32_t*)0x7fff001fec30 = 0x0;

    // 0x1415dd3de: cmp r8b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415dd3ef: mov dword ptr [rbp - 0x1fc], ecx
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint32_t*)0x7fff001fec34 = 0x0;

    // 0x1415dd434: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1415dd441: mov dword ptr [rbp - 0x1e8], r8d
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint8_t*)0x7fff001fec48 = 0x0;
    *(uint32_t*)0x7fff001fec48 = 0x0;

    // 0x1415dd448: cmp r8b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415dd451: mov dword ptr [rbp - 0x1e4], ecx
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint32_t*)0x7fff001fec4c = 0x0;

    // 0x1415dd4a2: mov dword ptr [rbp - 0x1d8], r8d
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint8_t*)0x7fff001fec58 = 0x0;
    *(uint32_t*)0x7fff001fec58 = 0x0;

    // 0x1415dd4a9: cmp r8b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415dd4af: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1415dd4c3: mov dword ptr [rbp - 0x1d4], ecx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint32_t*)0x7fff001fec5c = 0x0;

    // 0x1415dd508: cmp sil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1415dd516: mov qword ptr [rbp - 0x340], r9
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x0;
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint64_t*)0x7fff001feaf0 = v7069;

    // 0x1415dd51d: cmp r9b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415dd533: mov qword ptr [rbp - 0x330], rcx
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x0;
    *(uint8_t*)0x7fff001feb01 = 0x0;
    *(uint64_t*)0x7fff001feb00 = v7112;

    // 0x1415dd57b: mov qword ptr [rbp - 0x160], r8
    *(uint64_t*)0x7fff001fecd0 = v7223;

    // 0x1415dd582: cmp r8b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415dd588: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1415dd5a0: mov qword ptr [rbp - 0x2f0], rcx
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint64_t*)0x7fff001feb40 = v7290;

    // 0x1415dd5f4: cmp sil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1415dd603: mov qword ptr [rbp - 0x350], r8
    *(uint8_t*)0x7fff001feae7 = 0x0;
    *(uint8_t*)0x7fff001feae6 = 0x0;
    *(uint8_t*)0x7fff001feae5 = 0x0;
    *(uint8_t*)0x7fff001feae4 = 0x0;
    *(uint8_t*)0x7fff001feae3 = 0x0;
    *(uint8_t*)0x7fff001feae2 = 0x0;
    *(uint8_t*)0x7fff001feae1 = 0x0;
    *(uint64_t*)0x7fff001feae0 = v7436;

    // 0x1415dd60a: cmp r8b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415dd615: mov qword ptr [rbp - 0x348], rcx
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x0;
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x0;
    *(uint8_t*)0x7fff001feae9 = 0x0;
    *(uint64_t*)0x7fff001feae8 = v7470;

    // 0x1415dd658: cmp dil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1415dd668: mov qword ptr [rbp - 0x380], rdx
    *(uint8_t*)0x7fff001feab7 = 0x0;
    *(uint8_t*)0x7fff001feab6 = 0x0;
    *(uint8_t*)0x7fff001feab5 = 0x0;
    *(uint8_t*)0x7fff001feab4 = 0x0;
    *(uint8_t*)0x7fff001feab3 = 0x0;
    *(uint8_t*)0x7fff001feab2 = 0x0;
    *(uint8_t*)0x7fff001feab1 = 0x0;
    *(uint64_t*)0x7fff001feab0 = v7584;

    // 0x1415dd66f: cmp dl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415dd685: mov qword ptr [rbp - 0x378], rcx
    *(uint8_t*)0x7fff001feabf = 0x0;
    *(uint8_t*)0x7fff001feabe = 0x0;
    *(uint8_t*)0x7fff001feabd = 0x0;
    *(uint8_t*)0x7fff001feabc = 0x0;
    *(uint8_t*)0x7fff001feabb = 0x0;
    *(uint8_t*)0x7fff001feaba = 0x0;
    *(uint8_t*)0x7fff001feab9 = 0x0;
    *(uint64_t*)0x7fff001feab8 = v7627;

    // 0x1415dd6ff: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415dd706: mov qword ptr [rbp - 0x2c8], rsi
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v7789;

    // 0x1415dd712: mov dword ptr [rbp - 0xe8], edx
    *(uint32_t*)0x7fff001fed48 = 0x1;

    // 0x1415dd75d: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415dd764: mov qword ptr [rbp - 0x2c0], rsi
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v7899;

    // 0x1415dd771: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v7912;

    // 0x1415dd7b9: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415dd7c0: mov qword ptr [rbp - 0x2a8], rsi
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint64_t*)0x7fff001feb88 = v8025;

    // 0x1415dd7cc: mov dword ptr [rbp - 0x168], ecx
    *(uint32_t*)0x7fff001fecc8 = 0x1;

    // 0x1415dd7fe: mov qword ptr [rbp - 0x88], r11
    *(uint64_t*)0x7fff001feda8 = v7763;

    // 0x1415dd816: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415dd81d: mov qword ptr [rbp - 0x2a0], rsi
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v8142;

    // 0x1415dd82a: mov dword ptr [rbp - 0x178], ecx
    *(uint32_t*)0x7fff001fecb8 = 0x1;

    // 0x1415dd872: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415dd878: mov qword ptr [rbp - 0x298], rdx
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint64_t*)0x7fff001feb98 = v8257;

    // 0x1415dd887: mov dword ptr [rbp - 0x170], ecx
    *(uint32_t*)0x7fff001fecc0 = 0x1;

    // 0x1415dd89a: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t523;
    *(uint8_t*)0x7fff001fedfe = t524;
    *(uint8_t*)0x7fff001fedfd = t525;
    *(uint8_t*)0x7fff001fedfc = t526;
    *(uint8_t*)0x7fff001fedfb = t527;
    *(uint8_t*)0x7fff001fedfa = t528;
    *(uint8_t*)0x7fff001fedf9 = t529;
    *(uint64_t*)0x7fff001fedf8 = v8292;

    // 0x1415dd8b7: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t530;
    *(uint8_t*)0x7fff001fee0e = t531;
    *(uint8_t*)0x7fff001fee0d = t532;
    *(uint8_t*)0x7fff001fee0c = t533;
    *(uint8_t*)0x7fff001fee0b = t534;
    *(uint8_t*)0x7fff001fee0a = t535;
    *(uint8_t*)0x7fff001fee09 = t536;
    *(uint64_t*)0x7fff001fee08 = v8329;

    // 0x1415dd8bf: mov eax, ecx
    *(bytes<0>*)<sym> = t537;

    // 0x1415dd8c6: and eax, edx
    *(bytes<0>*)<sym> = t538;

    // 0x1415dd8c8: mov dword ptr [rbp - 0x118], eax
    *(uint8_t*)0x7fff001fed1b = t539;
    *(uint8_t*)0x7fff001fed1a = t540;
    *(uint8_t*)0x7fff001fed19 = t541;
    *(uint32_t*)0x7fff001fed18 = v8351;

    // 0x1415dd8ce: lea r8d, [rcx + 0xc]
    *(bytes<0>*)<sym> = t542;

    // 0x1415dd8d2: and r8d, edx
    *(bytes<0>*)<sym> = t543;

    // 0x1415dd8df: mov ecx, esi
    *(bytes<0>*)<sym> = t544;

    // 0x1415dd8e1: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t545;
    *(uint8_t*)0x7fff001fed26 = t546;
    *(uint8_t*)0x7fff001fed25 = t547;
    *(uint8_t*)0x7fff001fed24 = t548;
    *(uint8_t*)0x7fff001fed23 = t549;
    *(uint8_t*)0x7fff001fed22 = t550;
    *(uint8_t*)0x7fff001fed21 = t551;
    *(uint64_t*)0x7fff001fed20 = v8381;

    // 0x1415dd8e8: and ecx, edx
    *(bytes<0>*)<sym> = t552;

    // 0x1415dd8ea: mov dword ptr [rbp - 0x120], ecx
    *(uint8_t*)0x7fff001fed13 = t553;
    *(uint8_t*)0x7fff001fed12 = t554;
    *(uint8_t*)0x7fff001fed11 = t555;
    *(uint32_t*)0x7fff001fed10 = v8402;

    // 0x1415dd8f2: cmp r8d, 0xc
    *(bytes<0>*)<sym> = t556;

    // 0x1415dd8f9: lea edx, [rcx + rsi]
    *(bytes<0>*)<sym> = t557;

    // 0x1415dd910: mov qword ptr [rbp - 0x248], rsi
    *(uint8_t*)0x7fff001febef = t558;
    *(uint8_t*)0x7fff001febee = t559;
    *(uint8_t*)0x7fff001febed = t560;
    *(uint8_t*)0x7fff001febec = t561;
    *(uint8_t*)0x7fff001febeb = t562;
    *(uint8_t*)0x7fff001febea = t563;
    *(uint8_t*)0x7fff001febe9 = t564;
    *(uint64_t*)0x7fff001febe8 = v8455;

    // 0x1415dd919: test edx, 0x3ffffff
    *(bytes<0>*)<sym> = t565;

    // 0x1415dd923: and esi, ecx
    *(bytes<0>*)<sym> = t566;

    // 0x1415dd925: add esi, edi
    *(bytes<0>*)<sym> = t567;

    // 0x1415dd994: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v8610;

    // 0x1415dd9fb: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v8307;

    // 0x1415dda17: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v8752;

    // 0x1415dda32: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v8799;

    // 0x1415dda4d: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415dda57: mov dword ptr [rbp - 0x1e0], r11d
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint8_t*)0x7fff001fec50 = 0x1;
    *(uint32_t*)0x7fff001fec50 = 0x1;

    // 0x1415dda6b: mov qword ptr [rbp - 0x190], r12
    *(uint64_t*)0x7fff001feca0 = v8629;

    // 0x1415dda9a: mov qword ptr [rbp - 0x108], rdi
    *(uint64_t*)0x7fff001fed28 = v8829;

    // 0x1415ddaae: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415ddab5: mov qword ptr [rbp - 0x80], r11
    *(uint64_t*)0x7fff001fedb0 = v8960;

    // 0x1415ddaf8: cmp r14, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415ddb10: mov qword ptr [rbp - 0x238], rax
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v9058;

    // 0x1415ddb24: mov dword ptr [rbp - 0x1dc], edi
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x1;
    *(uint32_t*)0x7fff001fec54 = 0x1;

    // 0x1415ddb2f: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v9086;

    // 0x1415ddba4: mov qword ptr [rbp - 0xd0], r10
    *(uint64_t*)0x7fff001fed60 = v9223;

    // 0x1415ddbb6: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v9252;

    // 0x1415ddbba: mov qword ptr [rbp - 0x318], rsi
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x0;
    *(uint8_t*)0x7fff001feb1c = 0x0;
    *(uint8_t*)0x7fff001feb1b = 0x0;
    *(uint8_t*)0x7fff001feb1a = 0x0;
    *(uint8_t*)0x7fff001feb19 = 0x0;
    *(uint64_t*)0x7fff001feb18 = v9071;

    // 0x1415ddbd9: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v9182;

    // 0x1415ddbe6: cmp edx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415ddc05: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415ddc0c: test ecx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415ddc30: mov qword ptr [rbp - 0x198], r10
    *(uint64_t*)0x7fff001fec98 = v9457;

    // 0x1415ddc73: mov qword ptr [rbp - 0xc8], r10
    *(uint64_t*)0x7fff001fed68 = v9528;

    // 0x1415ddccb: cmp r13d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415ddcd2: mov dword ptr [rbp - 0x20], esi
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x1415ddcd8: cmp r14d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415ddd3d: cmp qword ptr [rbp - 0xc8], r12
    *(bytes<0>*)<sym> = v9528;

    // 0x1415ddd47: cmp r11, r12
    *(bytes<0>*)<sym> = v9570;

    // 0x1415ddd55: test r9d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415ddd6e: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415ddd94: mov dword ptr [rbp - 0xc0], r10d
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x1415dddaa: cmp r13d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415dddfc: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415dde0e: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415dde1a: cmp r12d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415dde30: test r10d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415dde50: mov qword ptr [rbp - 0x300], r14
    *(uint8_t*)0x7fff001feb37 = 0xe5;
    *(uint8_t*)0x7fff001feb36 = 0xed;
    *(uint8_t*)0x7fff001feb35 = 0x4c;
    *(uint8_t*)0x7fff001feb34 = 0xf;
    *(uint8_t*)0x7fff001feb33 = 0x95;
    *(uint8_t*)0x7fff001feb32 = 0x73;
    *(uint8_t*)0x7fff001feb31 = 0x40;
    *(uint64_t*)0x7fff001feb30 = v10270;

    // 0x1415dde77: mov qword ptr [rdx + rcx], r14
    *(uint8_t*)0x7fff001febc7 = 0xe5;
    *(uint8_t*)0x7fff001febc6 = 0xed;
    *(uint8_t*)0x7fff001febc5 = 0x4c;
    *(uint8_t*)0x7fff001febc4 = 0xf;
    *(uint8_t*)0x7fff001febc3 = 0x95;
    *(uint8_t*)0x7fff001febc2 = 0x73;
    *(uint8_t*)0x7fff001febc1 = 0x40;
    *(uint64_t*)0x7fff001febc0 = v10304;

    // 0x1415dde7f: add eax, 8
    *(bytes<0>*)<sym> = t568;

    // 0x1415dde87: and eax, edi
    *(bytes<0>*)<sym> = t569;

    // 0x1415dde89: cmp eax, dword ptr [rbp - 0x118]
    *(bytes<0>*)<sym> = t570;

    // 0x1415dde96: adc ecx, 0
    *(bytes<0>*)<sym> = t571;

    // 0x1415ddea2: and edx, edi
    *(bytes<0>*)<sym> = t572;

    // 0x1415ddea4: cmp edx, dword ptr [rbp - 0x120]
    *(bytes<0>*)<sym> = t573;

    // 0x1415ddeb5: movzx ecx, cx
    *(bytes<0>*)<sym> = t574;
    *(bytes<0>*)<sym> = t575;

    // 0x1415ddef2: mov qword ptr [rbp - 0x290], rax
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x95;
    *(uint8_t*)0x7fff001feba2 = 0x73;
    *(uint8_t*)0x7fff001feba1 = 0x40;
    *(uint64_t*)0x7fff001feba0 = v10475;

    // 0x1415ddf10: mov qword ptr [rbp - 0x2d8], rax
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x0;
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x0;
    *(uint64_t*)0x7fff001feb58 = v10494;

    // 0x1415ddf28: cmp rax, 6
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415ddf31: mov qword ptr [rbp - 0x2e0], rdx
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint64_t*)0x7fff001feb50 = v10516;

    // 0x1415ddf71: cmp rdi, rsi
    *(bytes<0>*)<sym> = v10623;

    // 0x1415ddff7: mov qword ptr [rbp - 0x310], rcx
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x0;
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0x0;
    *(uint8_t*)0x7fff001feb21 = 0x0;
    *(uint64_t*)0x7fff001feb20 = v10800;

    // 0x1415de003: mov dword ptr [rbp - 0x1d0], edx
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint8_t*)0x7fff001fec60 = 0x1;
    *(uint32_t*)0x7fff001fec60 = 0x1;

    // 0x1415de013: mov qword ptr [rbp - 0xc0], r10
    *(uint64_t*)0x7fff001fed70 = v10619;

    // 0x1415de042: mov qword ptr [rbp - 0xc8], r8
    *(uint64_t*)0x7fff001fed68 = v10789;

    // 0x1415de058: mov qword ptr [rbp - 0x308], rcx
    *(uint8_t*)0x7fff001feb2f = 0x0;
    *(uint8_t*)0x7fff001feb2e = 0x0;
    *(uint8_t*)0x7fff001feb2d = 0x0;
    *(uint8_t*)0x7fff001feb2c = 0x0;
    *(uint8_t*)0x7fff001feb2b = 0x0;
    *(uint8_t*)0x7fff001feb2a = 0x0;
    *(uint8_t*)0x7fff001feb29 = 0x0;
    *(uint64_t*)0x7fff001feb28 = v10920;

    // 0x1415de062: mov dword ptr [rbp - 0x1cc], edx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x1;
    *(uint32_t*)0x7fff001fec64 = 0x1;

    // 0x1415de0a8: mov qword ptr [rbp - 0x2f8], rdx
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint64_t*)0x7fff001feb38 = v11016;

    // 0x1415de0b8: mov dword ptr [rbp - 0x1c8], esi
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint8_t*)0x7fff001fec68 = 0x1;
    *(uint32_t*)0x7fff001fec68 = 0x1;

    // 0x1415de0c3: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v11047;

    // 0x1415de12e: mov qword ptr [rbp - 0x2b8], r8
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint64_t*)0x7fff001feb78 = v11177;

    // 0x1415de139: mov qword ptr [rbp - 0x2b0], rdx
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint64_t*)0x7fff001feb80 = v11192;

    // 0x1415de147: mov ebx, edx
    *(bytes<0>*)<sym> = t576;

    // 0x1415de149: neg ebx
    *(bytes<0>*)<sym> = t577;

    // 0x1415de14d: shr esi, 0x1e
    *(bytes<0>*)<sym> = t578;

    // 0x1415de15e: shr ebx, 0xf
    *(bytes<0>*)<sym> = t579;

    // 0x1415de16c: sub ecx, edx
    *(bytes<0>*)<sym> = t580;

    // 0x1415de16e: and ecx, r9d
    *(bytes<0>*)<sym> = t581;

    // 0x1415de173: cmp ax, cx
    *(bytes<0>*)<sym> = t582;

    // 0x1415de17a: add ebx, edi
    *(bytes<0>*)<sym> = t583;

    // 0x1415de181: and r9d, eax
    *(bytes<0>*)<sym> = t584;

    // 0x1415de184: cmp r8w, r9w
    *(bytes<0>*)<sym> = t585;

    // 0x1415de18c: test ebx, 0x7fff
    *(bytes<0>*)<sym> = t586;

    // 0x1415de1a0: test ecx, ecx
    *(bytes<0>*)<sym> = v11270;

    // 0x1415de1a6: lea ebx, [rsi + rax]
    *(bytes<0>*)<sym> = t587;

    // 0x1415de1a9: test ebx, 0x7fff
    *(bytes<0>*)<sym> = t588;

    // 0x1415de1b6: shl eax, 0xf
    *(bytes<0>*)<sym> = t589;

    // 0x1415de1b9: or eax, ecx
    *(bytes<0>*)<sym> = t590;

    // 0x1415de1c4: movzx ecx, dil
    *(bytes<0>*)<sym> = t591;
    *(bytes<0>*)<sym> = t592;

    // 0x1415de1c8: shl ecx, 0x1e
    *(bytes<0>*)<sym> = t593;

    // 0x1415de1cb: and eax, 0x3fffffff
    *(bytes<0>*)<sym> = t594;

    // 0x1415de1d0: or eax, ecx
    *(bytes<0>*)<sym> = t595;

    // 0x1415de1e5: add ecx, edx
    *(bytes<0>*)<sym> = t596;

    // 0x1415de1e7: add ecx, 0x778a3fd
    *(bytes<0>*)<sym> = t597;

    // 0x1415de1ed: mov qword ptr [rbp - 0x2d0], rcx
    *(uint8_t*)0x7fff001feb67 = t598;
    *(uint8_t*)0x7fff001feb66 = t599;
    *(uint8_t*)0x7fff001feb65 = t600;
    *(uint8_t*)0x7fff001feb64 = t601;
    *(uint8_t*)0x7fff001feb63 = t602;
    *(uint8_t*)0x7fff001feb62 = t603;
    *(uint8_t*)0x7fff001feb61 = t604;
    *(uint64_t*)0x7fff001feb60 = v11499;

    // 0x1415de1f6: shr ebx, 0x1f
    *(bytes<0>*)<sym> = t605;

    // 0x1415de38f: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x66;
    *(uint8_t*)0x7fff001fed66 = 0xf3;
    *(uint8_t*)0x7fff001fed65 = 0xe;
    *(uint8_t*)0x7fff001fed64 = 0xca;
    *(uint8_t*)0x7fff001fed63 = 0x19;
    *(uint8_t*)0x7fff001fed62 = 0x8f;
    *(uint8_t*)0x7fff001fed61 = 0x7d;
    *(uint64_t*)0x7fff001fed60 = v11998;

    // 0x1415de3fc: movzx r9d, bl
    *(bytes<0>*)<sym> = t606;

    // 0x1415de400: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t607;
    *(uint8_t*)0x7fff001fee16 = t608;
    *(uint8_t*)0x7fff001fee15 = t609;
    *(uint8_t*)0x7fff001fee14 = t610;
    *(uint8_t*)0x7fff001fee13 = t611;
    *(uint8_t*)0x7fff001fee12 = t612;
    *(uint8_t*)0x7fff001fee11 = t613;
    *(uint64_t*)0x7fff001fee10 = v12148;

    // 0x1415de449: mov qword ptr [rbp - 0x288], rax
    *(uint8_t*)0x7fff001febaf = t614;
    *(uint8_t*)0x7fff001febae = t615;
    *(uint8_t*)0x7fff001febad = t616;
    *(uint8_t*)0x7fff001febac = t617;
    *(uint8_t*)0x7fff001febab = t618;
    *(uint8_t*)0x7fff001febaa = t619;
    *(uint8_t*)0x7fff001feba9 = t620;
    *(uint64_t*)0x7fff001feba8 = v12197;

    // 0x1415de45f: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xf8a7d3c2854fc696;

    // 0x1415de465: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v12238;

    // 0x1415de4a2: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xf4ece93de8f9c1e6;

    // 0x1415de4a8: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1415de4e8: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xc3b71815d1ef7c77;

    // 0x1415de4f1: mov dword ptr [rbp - 0x1c4], eax
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint32_t*)0x7fff001fec6c = 0x0;

    // 0x1415de555: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x1b;
    *(uint8_t*)0x7fff001fec9e = 0x91;
    *(uint8_t*)0x7fff001fec9d = 0x17;
    *(uint8_t*)0x7fff001fec9c = 0x80;
    *(uint8_t*)0x7fff001fec9b = 0x27;
    *(uint8_t*)0x7fff001fec9a = 0xdc;
    *(uint8_t*)0x7fff001fec99 = 0xcd;
    *(uint64_t*)0x7fff001fec98 = v12511;

    // 0x1415de595: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v12595;

    // 0x1415de5b0: mov qword ptr [rbp - 0x280], rsi
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v12639;

    // 0x1415de5d4: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v12683;

    // 0x1415de5e2: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t621;
    *(uint8_t*)0x7fff001fedae = t622;
    *(uint8_t*)0x7fff001fedad = t623;
    *(uint8_t*)0x7fff001fedac = t624;
    *(uint8_t*)0x7fff001fedab = t625;
    *(uint8_t*)0x7fff001fedaa = t626;
    *(uint8_t*)0x7fff001feda9 = t627;
    *(uint64_t*)0x7fff001feda8 = v12696;

    // 0x1415de5f6: cmp r11, rcx
    *(bytes<0>*)<sym> = t628;

    // 0x1415de5fc: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = t629;
    *(uint8_t*)0x7fff001fee2f = t629;

    // 0x1415de63a: cmp r14, rcx
    *(bytes<0>*)<sym> = t630;

    // 0x1415de644: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v12811;

    // 0x1415de674: mov esi, eax
    *(bytes<0>*)<sym> = t631;

    // 0x1415de68c: cmp r14, rcx
    *(bytes<0>*)<sym> = t632;

    // 0x1415de693: mov dword ptr [rbp - 0x1b4], r13d
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = t633;
    *(uint32_t*)0x7fff001fec7c = t634;

    // 0x1415de73f: mov qword ptr [rbp - 0x190], rdi
    *(uint8_t*)0x7fff001feca7 = 0x3e;
    *(uint8_t*)0x7fff001feca6 = 0xcb;
    *(uint8_t*)0x7fff001feca5 = 0x7f;
    *(uint8_t*)0x7fff001feca4 = 0x54;
    *(uint8_t*)0x7fff001feca3 = 0xe5;
    *(uint8_t*)0x7fff001feca2 = 0xb6;
    *(uint8_t*)0x7fff001feca1 = 0x26;
    *(uint64_t*)0x7fff001feca0 = v13104;

    // 0x1415de779: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0xeb;
    *(uint8_t*)0x7fff001fed6e = 0xdf;
    *(uint8_t*)0x7fff001fed6d = 0xb9;
    *(uint8_t*)0x7fff001fed6c = 0x80;
    *(uint8_t*)0x7fff001fed6b = 0x39;
    *(uint8_t*)0x7fff001fed6a = 0x5;
    *(uint8_t*)0x7fff001fed69 = 0xdd;
    *(uint64_t*)0x7fff001fed68 = v13173;

    // 0x1415de7b3: movzx eax, sil
    *(bytes<0>*)<sym> = t635;
    *(bytes<0>*)<sym> = t636;

    // 0x1415de7b7: and eax, r13d
    *(bytes<0>*)<sym> = t637;

    // 0x1415de7ba: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t638;
    *(uint8_t*)0x7fff001fecf6 = t639;
    *(uint8_t*)0x7fff001fecf5 = t640;
    *(uint8_t*)0x7fff001fecf4 = t641;
    *(uint8_t*)0x7fff001fecf3 = t642;
    *(uint8_t*)0x7fff001fecf2 = t643;
    *(uint8_t*)0x7fff001fecf1 = t644;
    *(uint64_t*)0x7fff001fecf0 = v13258;

    // 0x1415de7ce: mov byte ptr [rbp - 3], cl
    *(uint8_t*)0x7fff001fee2d = 0x1c;

    // 0x1415de7e5: mov qword ptr [rbp - 0x278], rax
    *(uint8_t*)0x7fff001febbf = t645;
    *(uint8_t*)0x7fff001febbe = t646;
    *(uint8_t*)0x7fff001febbd = t647;
    *(uint8_t*)0x7fff001febbc = t648;
    *(uint8_t*)0x7fff001febbb = t649;
    *(uint8_t*)0x7fff001febba = t650;
    *(uint8_t*)0x7fff001febb9 = t651;
    *(uint64_t*)0x7fff001febb8 = v13308;

    // 0x1415de802: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v13341;

    // 0x1415de814: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v13360;

    // 0x1415de840: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v13420;

    // 0x1415de874: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xc174c56633822b6e;

    // 0x1415de87d: mov dword ptr [rbp - 0x1c0], eax
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint8_t*)0x7fff001fec70 = 0x0;
    *(uint32_t*)0x7fff001fec70 = 0x0;

    // 0x1415de8c4: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x51fa17afe3eae2de;

    // 0x1415de8cb: mov dword ptr [rbp - 0x1b8], edi
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint8_t*)0x7fff001fec78 = 0x0;
    *(uint32_t*)0x7fff001fec78 = 0x0;

    // 0x1415de90a: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xbf7d8032cc260b4f;

    // 0x1415de915: mov dword ptr [rbp - 0x1bc], ecx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint32_t*)0x7fff001fec74 = 0x0;

    // 0x1415de951: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x17;
    *(uint8_t*)0x7fff001fed76 = 0xae;
    *(uint8_t*)0x7fff001fed75 = 0xf9;
    *(uint8_t*)0x7fff001fed74 = 0xfe;
    *(uint8_t*)0x7fff001fed73 = 0xd7;
    *(uint8_t*)0x7fff001fed72 = 0x2a;
    *(uint8_t*)0x7fff001fed71 = 0x4a;
    *(uint64_t*)0x7fff001fed70 = v13762;

    // 0x1415de9b1: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v13711;

    // 0x1415de9bb: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t652;
    *(uint8_t*)0x7fff001fedae = t653;
    *(uint8_t*)0x7fff001fedad = t654;
    *(uint8_t*)0x7fff001fedac = t655;
    *(uint8_t*)0x7fff001fedab = t656;
    *(uint8_t*)0x7fff001fedaa = t657;
    *(uint8_t*)0x7fff001feda9 = t658;
    *(uint64_t*)0x7fff001feda8 = v13919;

    // 0x1415dea66: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t659;
    *(uint8_t*)0x7fff001fed3e = t660;
    *(uint8_t*)0x7fff001fed3d = t661;
    *(uint8_t*)0x7fff001fed3c = t662;
    *(uint8_t*)0x7fff001fed3b = t663;
    *(uint8_t*)0x7fff001fed3a = t664;
    *(uint8_t*)0x7fff001fed39 = t665;
    *(uint64_t*)0x7fff001fed38 = v14079;

    // 0x1415dea7f: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v14119;

    // 0x1415dea89: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v14137;

    // 0x1415deafe: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = t666;
    *(uint8_t*)0x7fff001feda6 = t667;
    *(uint8_t*)0x7fff001feda5 = t668;
    *(uint8_t*)0x7fff001feda4 = t669;
    *(uint8_t*)0x7fff001feda3 = t670;
    *(uint8_t*)0x7fff001feda2 = t671;
    *(uint8_t*)0x7fff001feda1 = t672;
    *(uint64_t*)0x7fff001feda0 = v14267;

    // 0x1415deeaf: mov qword ptr [rbp - 0x188], r10
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0xff;
    *(uint8_t*)0x7fff001fecaa = 0xff;
    *(uint8_t*)0x7fff001feca9 = 0xff;
    *(uint64_t*)0x7fff001feca8 = v15411;

    // 0x1415deec7: mov qword ptr [rbp - 0x128], 0
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = 0x0;

    // 0x1415def6e: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t673;
    *(uint8_t*)0x7fff001fecd6 = t674;
    *(uint8_t*)0x7fff001fecd5 = t675;
    *(uint8_t*)0x7fff001fecd4 = t676;
    *(uint8_t*)0x7fff001fecd3 = t677;
    *(uint8_t*)0x7fff001fecd2 = t678;
    *(uint8_t*)0x7fff001fecd1 = t679;
    *(uint64_t*)0x7fff001fecd0 = v15597;

    // 0x1415def78: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = t680;
    *(uint8_t*)0x7fff001fecb6 = t681;
    *(uint8_t*)0x7fff001fecb5 = t682;
    *(uint8_t*)0x7fff001fecb4 = t683;
    *(uint8_t*)0x7fff001fecb3 = t684;
    *(uint8_t*)0x7fff001fecb2 = t685;
    *(uint8_t*)0x7fff001fecb1 = t686;
    *(uint64_t*)0x7fff001fecb0 = v15616;

    // 0x1415df039: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v15777;

    // 0x1415df041: mov qword ptr [rbp - 0x170], rbx
    *(uint8_t*)0x7fff001fecc7 = t687;
    *(uint8_t*)0x7fff001fecc6 = t688;
    *(uint8_t*)0x7fff001fecc5 = t689;
    *(uint8_t*)0x7fff001fecc4 = t690;
    *(uint8_t*)0x7fff001fecc3 = t691;
    *(uint8_t*)0x7fff001fecc2 = t692;
    *(uint8_t*)0x7fff001fecc1 = t693;
    *(uint64_t*)0x7fff001fecc0 = v15833;

    // 0x1415df04c: mov qword ptr [rbp - 0x178], r8
    *(uint8_t*)0x7fff001fecbf = t694;
    *(uint8_t*)0x7fff001fecbe = t695;
    *(uint8_t*)0x7fff001fecbd = t696;
    *(uint8_t*)0x7fff001fecbc = t697;
    *(uint8_t*)0x7fff001fecbb = t698;
    *(uint8_t*)0x7fff001fecba = t699;
    *(uint8_t*)0x7fff001fecb9 = t700;
    *(uint64_t*)0x7fff001fecb8 = v15848;

    // 0x1415df06d: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = t701;
    *(uint8_t*)0x7fff001fed96 = t702;
    *(uint8_t*)0x7fff001fed95 = t703;
    *(uint8_t*)0x7fff001fed94 = t704;
    *(uint8_t*)0x7fff001fed93 = t705;
    *(uint8_t*)0x7fff001fed92 = t706;
    *(uint8_t*)0x7fff001fed91 = t707;
    *(uint64_t*)0x7fff001fed90 = v15877;

    // 0x1415df077: mov eax, dword ptr [rbp - 0x1b4]
    *(bytes<0>*)<sym> = t634;

    // 0x1415df086: movzx eax, al
    *(bytes<0>*)<sym> = t708;
    *(bytes<0>*)<sym> = t709;

    // 0x1415df08d: and r8d, eax
    *(bytes<0>*)<sym> = t710;

    // 0x1415df097: or r8d, eax
    *(bytes<0>*)<sym> = t711;

    // 0x1415df0b1: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0xe;
    *(uint8_t*)0x7fff001fed4e = 0xb0;
    *(uint8_t*)0x7fff001fed4d = 0x3b;
    *(uint8_t*)0x7fff001fed4c = 0x6a;
    *(uint8_t*)0x7fff001fed4b = 0x98;
    *(uint8_t*)0x7fff001fed4a = 0xa2;
    *(uint8_t*)0x7fff001fed49 = 0xda;
    *(uint64_t*)0x7fff001fed48 = v15980;

    // 0x1415df0be: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v15803;

    // 0x1415df0cd: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v16033;

    // 0x1415df0f4: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedc8 = v16029;

    // 0x1415df126: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t712;
    *(uint8_t*)0x7fff001fee1e = t713;
    *(uint8_t*)0x7fff001fee1d = t714;
    *(uint8_t*)0x7fff001fee1c = t715;
    *(uint8_t*)0x7fff001fee1b = t716;
    *(uint8_t*)0x7fff001fee1a = t717;
    *(uint8_t*)0x7fff001fee19 = t718;
    *(uint64_t*)0x7fff001fee18 = v15965;

    // 0x1415df138: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t719;
    *(uint8_t*)0x7fff001fed8e = t720;
    *(uint8_t*)0x7fff001fed8d = t721;
    *(uint8_t*)0x7fff001fed8c = t722;
    *(uint8_t*)0x7fff001fed8b = t723;
    *(uint8_t*)0x7fff001fed8a = t724;
    *(uint8_t*)0x7fff001fed89 = t725;
    *(uint64_t*)0x7fff001fed88 = v16172;

    // 0x1415df14b: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t726;
    *(uint8_t*)0x7fff001fecce = t727;
    *(uint8_t*)0x7fff001feccd = t728;
    *(uint8_t*)0x7fff001feccc = t729;
    *(uint8_t*)0x7fff001feccb = t730;
    *(uint8_t*)0x7fff001fecca = t731;
    *(uint8_t*)0x7fff001fecc9 = t732;
    *(uint64_t*)0x7fff001fecc8 = v16166;

    // 0x1415df1a2: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v16334;

    // 0x1415df262: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v16505;

    // 0x1415df2ba: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t733;
    *(uint8_t*)0x7fff001fedce = t734;
    *(uint8_t*)0x7fff001fedcd = t735;
    *(uint8_t*)0x7fff001fedcc = t736;
    *(uint8_t*)0x7fff001fedcb = t737;
    *(uint8_t*)0x7fff001fedca = t738;
    *(uint8_t*)0x7fff001fedc9 = t739;
    *(uint64_t*)0x7fff001fedc8 = v16681;

    // 0x1415df2c1: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = t740;
    *(uint8_t*)0x7fff001fed8e = t741;
    *(uint8_t*)0x7fff001fed8d = t742;
    *(uint8_t*)0x7fff001fed8c = t743;
    *(uint8_t*)0x7fff001fed8b = t744;
    *(uint8_t*)0x7fff001fed8a = t745;
    *(uint8_t*)0x7fff001fed89 = t746;
    *(uint64_t*)0x7fff001fed88 = v16700;

    // 0x1415df2e6: movzx eax, al
    *(bytes<0>*)<sym> = t747;
    *(bytes<0>*)<sym> = t748;

    // 0x1415df30b: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t749;
    *(uint8_t*)0x7fff001fed96 = t750;
    *(uint8_t*)0x7fff001fed95 = t751;
    *(uint8_t*)0x7fff001fed94 = t752;
    *(uint8_t*)0x7fff001fed93 = t753;
    *(uint8_t*)0x7fff001fed92 = t754;
    *(uint8_t*)0x7fff001fed91 = t755;
    *(uint64_t*)0x7fff001fed90 = v16752;

    // 0x1415df376: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t756;
    *(uint8_t*)0x7fff001fed56 = t757;
    *(uint8_t*)0x7fff001fed55 = t758;
    *(uint8_t*)0x7fff001fed54 = t759;
    *(uint8_t*)0x7fff001fed53 = t760;
    *(uint8_t*)0x7fff001fed52 = t761;
    *(uint8_t*)0x7fff001fed51 = t762;
    *(uint64_t*)0x7fff001fed50 = v16884;

    // 0x1415df381: lea eax, [r14 + 0x28]
    *(bytes<0>*)<sym> = t763;

    // 0x1415df38a: and eax, edx
    *(bytes<0>*)<sym> = t764;

    // 0x1415df38c: cmp eax, dword ptr [rbp - 0x118]
    *(bytes<0>*)<sym> = t765;

    // 0x1415df399: adc ecx, 0
    *(bytes<0>*)<sym> = t766;

    // 0x1415df39c: and edx, ecx
    *(bytes<0>*)<sym> = t767;

    // 0x1415df3a5: cmp edx, dword ptr [rbp - 0x120]
    *(bytes<0>*)<sym> = t768;

    // 0x1415df3c3: movzx ecx, cx
    *(bytes<0>*)<sym> = t769;
    *(bytes<0>*)<sym> = t770;

    // 0x1415df418: cmp qword ptr [rbp - 0x2d8], rcx
    *(bytes<0>*)<sym> = v10494;

    // 0x1415df423: cmp rdx, rcx
    *(bytes<0>*)<sym> = v17033;

    // 0x1415df458: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t771;
    *(uint8_t*)0x7fff001fedd6 = t772;
    *(uint8_t*)0x7fff001fedd5 = t773;
    *(uint8_t*)0x7fff001fedd4 = t774;
    *(uint8_t*)0x7fff001fedd3 = t775;
    *(uint8_t*)0x7fff001fedd2 = t776;
    *(uint8_t*)0x7fff001fedd1 = t777;
    *(uint64_t*)0x7fff001fedd0 = v17177;

    // 0x1415df4d4: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v17316;

    // 0x1415df4e8: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v17337;

    // 0x1415df525: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v17403;

    // 0x1415df52f: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v17422;

    // 0x1415df655: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = t778;
    *(uint8_t*)0x7fff001fed7e = t779;
    *(uint8_t*)0x7fff001fed7d = t780;
    *(uint8_t*)0x7fff001fed7c = t781;
    *(uint8_t*)0x7fff001fed7b = t782;
    *(uint8_t*)0x7fff001fed7a = t783;
    *(uint8_t*)0x7fff001fed79 = t784;
    *(uint64_t*)0x7fff001fed78 = v17776;

    // 0x1415df739: mov qword ptr [rbp - 0x110], r15
    *(uint8_t*)0x7fff001fed27 = t785;
    *(uint8_t*)0x7fff001fed26 = t786;
    *(uint8_t*)0x7fff001fed25 = t787;
    *(uint8_t*)0x7fff001fed24 = t788;
    *(uint8_t*)0x7fff001fed23 = t789;
    *(uint8_t*)0x7fff001fed22 = t790;
    *(uint8_t*)0x7fff001fed21 = t791;
    *(uint64_t*)0x7fff001fed20 = v18071;

    // 0x1415df786: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t792;
    *(uint8_t*)0x7fff001fee0e = t793;
    *(uint8_t*)0x7fff001fee0d = t794;
    *(uint8_t*)0x7fff001fee0c = t795;
    *(uint8_t*)0x7fff001fee0b = t796;
    *(uint8_t*)0x7fff001fee0a = t797;
    *(uint8_t*)0x7fff001fee09 = t798;
    *(uint64_t*)0x7fff001fee08 = v18163;

    // 0x1415df804: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = t799;
    *(uint8_t*)0x7fff001fec96 = t800;
    *(uint8_t*)0x7fff001fec95 = t801;
    *(uint8_t*)0x7fff001fec94 = t802;
    *(uint8_t*)0x7fff001fec93 = t803;
    *(uint8_t*)0x7fff001fec92 = t804;
    *(uint8_t*)0x7fff001fec91 = t805;
    *(uint64_t*)0x7fff001fec90 = v18290;

    // 0x1415e06b8: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x1f;
    *(uint8_t*)0x7fff001fee05 = 0xff;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0xff;
    *(uint8_t*)0x7fff001fee02 = 0xff;
    *(uint8_t*)0x7fff001fee01 = 0xff;
    *(uint64_t*)0x7fff001fee00 = v22748;

    // 0x1415e06bf: cmp rdx, r12
    *(bytes<0>*)<sym> = 0x1;

    // 0x1415e06cc: cmp rax, r12
    *(bytes<0>*)<sym> = 0x1;

    // 0x1415e06e7: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0xff;
    *(uint8_t*)0x7fff001fee26 = 0xff;
    *(uint8_t*)0x7fff001fee25 = 0xff;
    *(uint8_t*)0x7fff001fee24 = 0xff;
    *(uint8_t*)0x7fff001fee23 = 0xff;
    *(uint8_t*)0x7fff001fee22 = 0xff;
    *(uint8_t*)0x7fff001fee21 = 0xff;
    *(uint64_t*)0x7fff001fee20 = v22828;
```
