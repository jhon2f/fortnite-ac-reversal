# Devirtualized pseudocode — chain bdll_1803dc27c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803dc27c` |
| seed | `0x94a4e52ca7579ddb` |
| insns_emulated | `4000` |
| expected_insns | `1192` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x180eff3a1` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3512 |
| raw mem_writes | 4115 |
| stmts after lifting | 7627 |
| constant-only writes before fold | 5169 |
| constant-only writes after fold  | 5169 |
| byte-stores coalesced | 424 |
| stmts killed by DCE | 4251 |
| CSE duplicate RHS avoided | 64 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.20 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xc9454ca5b97e9b05
   rdx = 0x7b0c0703749ef7f3
   r12 = 0x7fff001fee40
   r13 = 0x0
   rsp = 0x7fff001fecb0
   rip = 0x180eff3a3
```

## CSE common sub-expressions

```
    t1 = (v2831 + v2833)
    t2 = (v2837 >> 0x28)
    t3 = (v2848 & v2835)
    t4 = zext<?>(v2865)
    t5 = (v2866 << 0x28)
    t6 = (v2874 | v2850)
    t7 = (v3030 - v2888)
    t8 = (v3116 - v3028)
    t9 = (v3118 + v3109)
   t10 = (v3134 + v3126)
   t11 = (v3155 - v3032)
   t12 = (v3168 + v3148)
   t13 = (v3228 + v3176)
   t14 = concat(extract<63:8>(v2247), 0x0)
   t15 = zext<?>(v3525)
   t16 = concat(extract<63:8>(v3526), 0x0)
   t17 = (v4214 ^ v4212)
   t18 = (v4216 * v4212)
   t19 = (v4227 >> 0x3c)
   t20 = (v4236 >> 0x20)
   t21 = (v4238 >> (zext<64>(extract<7:0>(v4229)) & 0x3f))
   t22 = (v4245 ^ v4223)
   t23 = (v4259 * v4212)
   t24 = (v4272 ^ v4270)
   t25 = (v4274 * v4270)
   t26 = (v4285 >> 0x3c)
   t27 = (v4294 >> 0x20)
   t28 = (v4296 >> (zext<64>(extract<7:0>(v4287)) & 0x3f))
   t29 = (v4303 ^ v4281)
   t30 = (v4310 * v4270)
   t31 = (v4266 ^ v4317)
   t32 = concat(0x0, ((v4465 == 0) ? 0x1 : 0x0))
   t33 = concat(0x0, ((v4465 == 1) ? 0x1 : 0x0))
   t34 = (v4497 ^ v4495)
   t35 = (v4499 * v4495)
   t36 = (v4510 >> 0x3c)
   t37 = (v4519 >> 0x20)
   t38 = (v4521 >> (zext<64>(extract<7:0>(v4512)) & 0x3f))
   t39 = (v4528 ^ v4506)
   t40 = (v4535 * v4495)
   t41 = (v4542 ^ v4317)
   t42 = concat(0x0, ((v4568 == 0) ? 0x1 : 0x0))
   t43 = concat(0x0, ((v4568 == 1) ? 0x1 : 0x0))
   t44 = (v4591 ^ v4589)
   t45 = (v4604 * v4589)
   t46 = (v4615 >> 0x3c)
   t47 = (v4624 >> 0x20)
   t48 = (v4626 >> (zext<64>(extract<7:0>(v4617)) & 0x3f))
   t49 = (v4633 ^ v4611)
   t50 = (v4640 * v4589)
   t51 = zext<?>(v4651)
   t52 = concat(extract<63:8>(v4652), (((v4465 == 1) ? 0x1 : 0x0) & ((v4568 == 1) ? 0x1 : 0x0)))
   t53 = concat(extract<63:8>(v4652), ((((v4465 == 1) ? 0x1 : 0x0) & ((v4568 == 1) ? 0x1 : 0x0)) & 0x1))
   t54 = (v4647 ^ v4317)
   t55 = concat(0x0, ((v4697 == 0) ? 0x1 : 0x0))
   t56 = concat(0x0, ((v4697 == 1) ? 0x1 : 0x0))
   t57 = zext<?>(v4714)
   t58 = (v4726 ^ v4724)
   t59 = (v4728 * v4724)
   t60 = (v4739 >> 0x3c)
   t61 = (v4748 >> 0x20)
   t62 = (v4750 >> (zext<64>(extract<7:0>(v4741)) & 0x3f))
   t63 = (v4757 ^ v4735)
   t64 = (v4764 * v4724)
   t65 = (v4771 ^ v4317)
   t66 = zext<?>(v4902)
   t67 = zext<?>(v4912)
   t68 = (v4952 + v4782)
   t69 = (v4954 + v4933)
   t70 = (v4962 * v4913)
   t71 = concat(extract<63:8>(v4715), 0x1)
   t72 = (v5340 - v4974)
   t73 = (v5361 + v5342)
   t74 = concat(extract<63:8>(v4715), 0x0)
   t75 = (v5857 + v5839)
   t76 = (v5859 - v5861)
   t77 = (v5871 + v5863)
   t78 = (v5931 - v5912)
   t79 = (v5981 + v5933)
   t80 = (v6316 + v5857)
   t81 = (v6323 - v5371)
   t82 = (v6339 - v6162)
   t83 = (v6355 + v6347)
   t84 = (v6375 + v4970)
   t85 = (v6383 + v5912)
   t86 = (v6391 + v6162)
   t87 = (v6409 + v6407)
   t88 = (v5583 - v6444)
   t89 = (v5624 - v6444)
   t90 = (v6507 + v6527)
   t91 = (v6517 - v6527)
   t92 = (v6598 - v6596)
   t93 = (v6649 - v6647)
   t94 = (v6746 | v6750)
   t95 = (v6752 | v6759)
   t96 = (v6761 | v6768)
   t97 = (v6777 | v6739)
   t98 = (v6791 * v6784)
   t99 = (v6797 + v6793)
  t100 = (v6799 * v6596)
  t101 = (v6830 * v6826)
  t102 = (v6832 + v6824)
  t103 = (v6844 * v6824)
  t104 = (v6850 * v6826)
  t105 = (v6846 + v6852)
  t106 = (v6856 * v4913)
  t107 = (v6836 + v6864)
  t108 = (v6852 - v6864)
  t109 = (v6902 + v6868)
  t110 = (v6925 | v6759)
  t111 = (v6927 | v6748)
  t112 = (v6934 | v6886)
  t113 = (v7212 + v7214)
  t114 = (v7216 + v7205)
  t115 = concat(0x0, (0xc2 - extract<7:0>(v7224)))
  t116 = (v7318 + v4775)
  t117 = (v7361 + v7214)
  t118 = (v7363 + v7375)
  t119 = concat(0x0, extract<7:0>(v7224))
  t120 = concat(0x969ffc471f74be, (0x4 - extract<7:0>(v7224)))
  t121 = concat(0x969ffc471f74, zext<16>((0x4 - extract<7:0>(v7224))))
  t122 = zext<?>(v7425)
  t123 = concat(extract<63:8>(v7426), (extract<7:0>(v7326) - extract<7:0>(v7224)))
  t124 = concat(extract<63:8>(v7426), ((extract<7:0>(v7326) - extract<7:0>(v7224)) - (0x4 - extract<7:0>(v7224))))
  t125 = zext<?>(v7444)
  t126 = concat(extract<63:8>(v7445), (extract<7:0>(v7382) - extract<7:0>(v7224)))
  t127 = zext<?>(v7455)
  t128 = concat(extract<63:8>(v7445), ((extract<7:0>(v7382) - extract<7:0>(v7224)) - (0x4 - extract<7:0>(v7224))))
  t129 = zext<?>(v7472)
  t130 = concat(extract<63:8>(v7475), (v4901 & ((v4697 == 1) ? 0x1 : 0x0)))
  t131 = zext<?>(v7484)
  t132 = concat(extract<63:16>(v7485), (zext<16>(((extract<7:0>(v7326) - extract<7:0>(v7224)) - (0x4 - extract<7:0>(v7224)))) * zext<?>((v4901 & ((v4697 == 1) ? 0x1 : 0x0)))))
  t133 = concat(extract<63:8>(v7456), (extract<7:0>(v7455) + extract<7:0>((zext<16>(((extract<7:0>(v7326) - extract<7:0>(v7224)) - (0x4 - extract<7:0>(v7224)))) * zext<?>((v4901 & ((v4697 == 1) ? 0x1 : 0x0)))))))
  t134 = concat(extract<63:8>(v7445), (((extract<7:0>(v7382) - extract<7:0>(v7224)) - (0x4 - extract<7:0>(v7224))) - extract<7:0>((zext<16>(((extract<7:0>(v7326) - extract<7:0>(v7224)) - (0x4 - extract<7:0>(v7224)))) * zext<?>((v4901 & ((v4697 == 1) ? 0x1 : 0x0)))))))
  t135 = zext<?>(v7507)
  t136 = concat(extract<63:16>(v7508), zext<16>((((extract<7:0>(v7382) - extract<7:0>(v7224)) - (0x4 - extract<7:0>(v7224))) - extract<7:0>((zext<16>(((extract<7:0>(v7326) - extract<7:0>(v7224)) - (0x4 - extract<7:0>(v7224)))) * zext<?>((v4901 & ((v4697 == 1) ? 0x1 : 0x0))))))))
  t137 = zext<?>(v7514)
  t138 = concat(extract<63:8>(v7515), ((((extract<7:0>(v7382) - extract<7:0>(v7224)) - (0x4 - extract<7:0>(v7224))) - extract<7:0>((zext<16>(((extract<7:0>(v7326) - extract<7:0>(v7224)) - (0x4 - extract<7:0>(v7224)))) * zext<?>((v4901 & ((v4697 == 1) ? 0x1 : 0x0)))))) + (extract<7:0>(v7455) + extract<7:0>((zext<16>(((extract<7:0>(v7326) - extract<7:0>(v7224)) - (0x4 - extract<7:0>(v7224)))) * zext<?>((v4901 & ((v4697 == 1) ? 0x1 : 0x0))))))))
  t139 = (v7224 >> 0x8)
  t140 = (v7586 - v7579)
  t141 = concat(extract<63:8>(v7473), (((v4697 == 1) ? 0x1 : 0x0) & 0x1))
  t142 = concat(extract<63:8>(v7473), ((((v4697 == 1) ? 0x1 : 0x0) & 0x1) & ((v4568 == 1) ? 0x1 : 0x0)))
  t143 = zext<?>(v7623)
  t144 = zext<?>(v7628)
  t145 = (v7636 - v7600)
  t146 = (v7326 >> 0x8)
  t147 = (v7652 - v7600)
  t148 = (v7659 - v7648)
  t149 = (v7667 * v7629)
  t150 = (v7382 >> 0x8)
  t151 = (v7679 - v7600)
  t152 = (v7600 + v7648)
  t153 = (v7686 - v7648)
  t154 = (v7694 + v7675)
  t155 = (v7702 - v7675)
  t156 = (v7728 + v7710)
  t157 = (v7740 - v7732)
  t158 = concat(extract<63:8>(v7710), 0xb9)
  t159 = concat(extract<63:8>(v7710), (0xb9 - ((((extract<7:0>(v7382) - extract<7:0>(v7224)) - (0x4 - extract<7:0>(v7224))) - extract<7:0>((zext<16>(((extract<7:0>(v7326) - extract<7:0>(v7224)) - (0x4 - extract<7:0>(v7224)))) * zext<?>((v4901 & ((v4697 == 1) ? 0x1 : 0x0)))))) + (extract<7:0>(v7455) + extract<7:0>((zext<16>(((extract<7:0>(v7326) - extract<7:0>(v7224)) - (0x4 - extract<7:0>(v7224)))) * zext<?>((v4901 & ((v4697 == 1) ? 0x1 : 0x0)))))))))
  t160 = concat(extract<63:16>(v7710), 0x0)
  t161 = concat(extract<63:8>(v7774), ((((extract<7:0>(v7382) - extract<7:0>(v7224)) - (0x4 - extract<7:0>(v7224))) - extract<7:0>((zext<16>(((extract<7:0>(v7326) - extract<7:0>(v7224)) - (0x4 - extract<7:0>(v7224)))) * zext<?>((v4901 & ((v4697 == 1) ? 0x1 : 0x0)))))) + (extract<7:0>(v7455) + extract<7:0>((zext<16>(((extract<7:0>(v7326) - extract<7:0>(v7224)) - (0x4 - extract<7:0>(v7224)))) * zext<?>((v4901 & ((v4697 == 1) ? 0x1 : 0x0))))))))
  t162 = (v7794 >> 0x30)
  t163 = (v7756 >> 0x20)
  t164 = concat(extract<63:8>(v7515), 0xda)
  t165 = concat(extract<63:8>(v7515), 0xed)
  t166 = (v8476 * v4913)
  t167 = (v8466 - v8484)
  t168 = (v8496 + v8488)
  t169 = (v8488 - v8506)
  t170 = (v8518 + v8510)
  t171 = (v8540 + v8532)
  t172 = (v8532 - v8550)
  t173 = (v8564 + v8562)
  t174 = (v8588 + v8484)
  t175 = (v8596 + v8506)
  t176 = (v8612 + v8550)
  t177 = (v8636 + v8628)
  t178 = (v8638 + v6423)
  t179 = (v12317 - v12336)
  t180 = (v12434 + v12336)
  t181 = (v12459 + v12334)
  t182 = (v12332 - v12466)
  t183 = (v12482 + v12474)
  t184 = (v12610 + v12466)
  t185 = (v12612 + v12606)
  t186 = (v12741 + v12334)
  t187 = (v12743 + v12734)
  t188 = (v12759 + v12334)
  t189 = (v12761 + v12771)
  t190 = zext<?>(v12809)
  t191 = zext<?>(v12812)
  t192 = zext<?>(v12828)
  t193 = zext<?>(v12990)
  t194 = zext<?>(v12993)
  t195 = zext<?>(v13025)
  t196 = zext<?>(v13288)
  t197 = concat(extract<63:8>(v13289), extract<7:0>(v12751))
  t198 = concat(extract<63:8>(v13289), (extract<7:0>(v12751) + 0xd0))
  t199 = concat(extract<63:16>(v13289), 0x0)
  t200 = zext<?>(v13311)
  t201 = concat(extract<63:8>(v13312), 0x0)
  t202 = zext<?>(v13428)
  t203 = concat(extract<63:8>(v13429), extract<7:0>(v12778))
  t204 = concat(extract<63:8>(v13429), (extract<7:0>(v12778) + 0xd0))
  t205 = concat(extract<63:16>(v13429), 0x0)
  t206 = zext<?>(v13467)
  t207 = concat(extract<63:8>(v13463), 0xb)
  t208 = zext<?>(v13521)
  t209 = concat(extract<63:8>(v13517), 0x0)
  t210 = concat(extract<63:8>(v13312), 0x30)
  t211 = (v12751 >> 0x20)
  t212 = zext<?>(v13682)
  t213 = zext<?>(v13691)
  t214 = (v12778 >> 0x20)
  t215 = zext<?>(v13799)
  t216 = zext<?>(v13824)
  t217 = (v15538 - v15536)
  t218 = (v15529 + v15540)
  t219 = (v15556 + v15548)
  t220 = (v15653 >> 0x29)
  t221 = zext<?>(v15664)
  t222 = zext<?>(v15667)
  t223 = zext<?>(v15675)
  t224 = zext<?>(v15684)
  t225 = (v15685 << 0x29)
  t226 = (v15700 & v15489)
  t227 = (v15702 | v15693)
  t228 = (v15729 + v15540)
  t229 = (v15744 + v15736)
  t230 = (v15794 + v15540)
  t231 = (v15851 + v15801)
  t232 = (v16091 + v12349)
  t233 = (v18562 * v18558)
  t234 = (v18794 * v18796)
  t235 = (v18855 * v18849)
  t236 = (v18857 + v18798)
  t237 = (v18796 * v18853)
  t238 = (v18849 * v18792)
  t239 = (v18869 + v18877)
  t240 = (v18873 + v18879)
  t241 = (v18904 + v18861)
  t242 = (v18920 * v18560)
  t243 = (v18930 * v18926)
  t244 = (v18937 + v18922)
  t245 = (v18926 * v18918)
  t246 = (v18949 + v18570)
  t247 = (v18961 + v18941)
  t248 = (v19019 + v16095)
  t249 = (v19031 + v19011)
  t250 = (v19047 * v19049)
  t251 = (v19063 * v19057)
  t252 = (v19061 * v19049)
  t253 = (v19049 >> 0x31)
  t254 = (v19065 + v19051)
  t255 = (v19057 * v19045)
  t256 = (v19069 + v19092)
  t257 = (v19107 + v19111)
  t258 = (v19138 + v19099)
  t259 = zext<?>(v19233)
  t260 = zext<?>(v19244)
  t261 = zext<?>(v19254)
  t262 = zext<?>(v19257)
  t263 = zext<?>(v19276)
  t264 = zext<?>(v19286)
  t265 = concat(0x0, (((~(v19303) & ~(v19307)) == 1) ? 0x1 : 0x0))
  t266 = zext<?>(v19311)
  t267 = zext<?>(v19320)
  t268 = zext<?>(v19329)
  t269 = zext<?>(v19337)
  t270 = zext<?>(v19345)
  t271 = zext<?>(v19362)
  t272 = concat(extract<63:8>(v19363), (extract<7:0>(v19362) + 0x1))
  t273 = concat(extract<63:8>(v19330), (((~(v19380) & ~(v19384)) == 1) ? 0x1 : 0x0))
  t274 = concat(0x0, ((v19393 == 1) ? 0x1 : 0x0))
  t275 = concat(0x0, ((((~(v19303) & ~(v19307)) == 1) ? 0x1 : 0x0) & ((v19393 == 1) ? 0x1 : 0x0)))
  t276 = concat(0x0, (((((~(v19303) & ~(v19307)) == 1) ? 0x1 : 0x0) & ((v19393 == 1) ? 0x1 : 0x0)) | (((~(v19380) & ~(v19384)) == 1) ? 0x1 : 0x0)))
  t277 = concat(0x0, ((((((~(v19303) & ~(v19307)) == 1) ? 0x1 : 0x0) & ((v19393 == 1) ? 0x1 : 0x0)) | (((~(v19380) & ~(v19384)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v19362) + 0x1)))
  t278 = zext<?>(v19420)
  t279 = zext<?>(v19423)
  t280 = zext<?>(v19431)
  t281 = zext<?>(v19439)
  t282 = (v19449 ^ v19447)
  t283 = (v19451 * v19447)
  t284 = (v19462 >> 0x3c)
  t285 = (v19471 >> 0x20)
  t286 = (v19473 >> (zext<64>(extract<7:0>(v19464)) & 0x3f))
  t287 = (v19480 ^ v19458)
  t288 = (v19487 * v19447)
  t289 = (v19500 ^ v19498)
  t290 = (v19502 * v19498)
  t291 = (v19513 >> 0x3c)
  t292 = (v19522 >> 0x20)
  t293 = (v19524 >> (zext<64>(extract<7:0>(v19515)) & 0x3f))
  t294 = (v19531 ^ v19509)
  t295 = (v19538 * v19498)
  t296 = (v19494 ^ v19545)
  t297 = (v19556 ^ v19549)
  t298 = (v19567 ^ v19565)
  t299 = (v19569 * v19565)
  t300 = (v19580 >> 0x3c)
  t301 = (v19589 >> 0x20)
  t302 = (v19591 >> (zext<64>(extract<7:0>(v19582)) & 0x3f))
  t303 = (v19598 ^ v19576)
  t304 = (v19605 * v19565)
  t305 = (v19612 ^ v19545)
  t306 = (v19623 ^ v19616)
  t307 = (v19440 ^ v19632)
  t308 = (v19634 * v19632)
  t309 = (v19645 >> 0x3c)
  t310 = (v19654 >> 0x20)
  t311 = (v19656 >> (zext<64>(extract<7:0>(v19647)) & 0x3f))
  t312 = (v19625 | v19558)
  t313 = (v19663 ^ v19641)
  t314 = (v19677 * v19632)
  t315 = (v19684 ^ v19545)
  t316 = (v19695 ^ v19688)
  t317 = (v19697 | v19670)
  t318 = concat(0x0, ((v19709 == 1) ? 0x1 : 0x0))
  t319 = (v19238 & 0xffffffffffffff00)
  t320 = (v19785 | v19787)
  t321 = (v20044 + v20046)
  t322 = (v20048 + v20037)
  t323 = concat(0xb67486a61b3436, (0xc2 - extract<7:0>(v20056)))
  t324 = (v20117 + v20046)
  t325 = (v20119 + v20110)
  t326 = concat(0x0, extract<7:0>(v20056))
  t327 = concat(0x0, (0x1b - extract<7:0>(v20056)))
  t328 = zext<?>(v20196)
  t329 = concat(extract<63:8>(v20197), (extract<7:0>(v20127) - extract<7:0>(v20056)))
  t330 = zext<?>(v20207)
  t331 = concat(extract<63:16>(v20208), zext<16>((extract<7:0>(v20127) - extract<7:0>(v20056))))
  t332 = zext<?>(v20214)
  t333 = concat(0x0, -(extract<7:0>(v20056)))
  t334 = concat(0x0, (-(extract<7:0>(v20056)) - (extract<7:0>(v20127) - extract<7:0>(v20056))))
  t335 = concat(extract<63:8>(v20197), 0x0)
  t336 = concat(extract<63:8>(v19287), 0x0)
  t337 = concat(extract<63:8>(v20215), 0x0)
  t338 = zext<?>(v20266)
  t339 = concat(extract<63:8>(v20267), 0x0)
  t340 = concat(extract<63:8>(v20210), 0x0)
  t341 = concat(0x0, ((-(extract<7:0>(v20056)) - (extract<7:0>(v20127) - extract<7:0>(v20056))) + 0xc2))
  t342 = zext<?>(v20372)
  t343 = concat(extract<63:16>(v20373), 0x0)
  t344 = zext<?>(v20416)
  t345 = concat(extract<63:16>(v20417), 0x0)
  t346 = zext<?>(v20423)
  t347 = (v20056 >> 0x8)
  t348 = (v20484 - v20477)
  t349 = (v20567 - v20569)
  t350 = (v20579 + v20569)
  t351 = concat(extract<63:8>(v20721), extract<7:0>((v20188 + v20210)))
  t352 = concat(extract<63:8>(v20424), extract<7:0>((v20188 + v20210)))
  t353 = (v20769 - v20739)
  t354 = (v20127 >> 0x8)
  t355 = (v20791 - v20783)
  t356 = (v20783 + v20810)
  t357 = -(v20783)
  t358 = (v20816 - v20810)
  t359 = (v20824 + v20832)
  t360 = (v20798 - v20810)
  t361 = (v20917 >> 0x30)
  t362 = (v20905 >> 0x20)
  t363 = concat(extract<63:8>(v20919), 0xaf)
  t364 = concat(extract<63:8>(v20919), 0x37)
  t365 = concat(extract<63:16>(v20919), 0x0)
  t366 = zext<?>(v20965)
  t367 = zext<?>(v21034)
  t368 = concat(extract<63:8>(v21035), (extract<7:0>((v20966 + v20500)) + 0xa8))
  t369 = concat(0x803e00, (0x68 - (extract<7:0>((v20966 + v20500)) + 0xa8)))
  t370 = concat(0x323600, (extract<7:0>((v20966 + v20500)) + 0xa8))
  t371 = zext<?>(v21512)
  t372 = concat(extract<63:16>(v21513), 0x0)
  t373 = concat(extract<63:8>(v21515), 0x6f)
  t374 = (v21882 << 0x31)
  t375 = (v21925 | v21937)
  t376 = (v21884 << 0x6)
  t377 = (v21962 + v21944)
  t378 = (v21923 << 0x6)
  t379 = (v21988 + v21944)
  t380 = (v22834 - v22819)
  t381 = (v22836 - v22827)
  t382 = (v22863 + v22855)
  t383 = (v22827 + v22819)
  t384 = extract<63:56>(v2059)
  t385 = extract<55:48>(v2059)
  t386 = extract<47:40>(v2059)
  t387 = extract<39:32>(v2059)
  t388 = extract<31:24>(v2059)
  t389 = extract<23:16>(v2059)
  t390 = extract<15:8>(v2059)
  t391 = extract<63:56>(v2050)
  t392 = extract<55:48>(v2050)
  t393 = extract<47:40>(v2050)
  t394 = extract<39:32>(v2050)
  t395 = extract<31:24>(v2050)
  t396 = extract<23:16>(v2050)
  t397 = extract<15:8>(v2050)
  t398 = extract<63:56>(v2056)
  t399 = extract<55:48>(v2056)
  t400 = extract<47:40>(v2056)
  t401 = extract<39:32>(v2056)
  t402 = extract<31:24>(v2056)
  t403 = extract<23:16>(v2056)
  t404 = extract<15:8>(v2056)
  t405 = extract<63:56>(v2048)
  t406 = extract<55:48>(v2048)
  t407 = extract<47:40>(v2048)
  t408 = extract<39:32>(v2048)
  t409 = extract<31:24>(v2048)
  t410 = extract<23:16>(v2048)
  t411 = extract<15:8>(v2048)
  t412 = extract<63:56>(v2049)
  t413 = extract<55:48>(v2049)
  t414 = extract<47:40>(v2049)
  t415 = extract<39:32>(v2049)
  t416 = extract<31:24>(v2049)
  t417 = extract<23:16>(v2049)
  t418 = extract<15:8>(v2049)
  t419 = extract<63:56>(v2055)
  t420 = extract<55:48>(v2055)
  t421 = extract<47:40>(v2055)
  t422 = extract<39:32>(v2055)
  t423 = extract<31:24>(v2055)
  t424 = extract<23:16>(v2055)
  t425 = extract<15:8>(v2055)
  t426 = extract<63:56>(v2054)
  t427 = extract<55:48>(v2054)
  t428 = extract<47:40>(v2054)
  t429 = extract<39:32>(v2054)
  t430 = extract<31:24>(v2054)
  t431 = extract<23:16>(v2054)
  t432 = extract<15:8>(v2054)
  t433 = extract<63:56>(v2051)
  t434 = extract<55:48>(v2051)
  t435 = extract<47:40>(v2051)
  t436 = extract<39:32>(v2051)
  t437 = extract<31:24>(v2051)
  t438 = extract<23:16>(v2051)
  t439 = extract<15:8>(v2051)
  t440 = extract<63:56>(v2247)
  t441 = extract<55:48>(v2247)
  t442 = extract<47:40>(v2247)
  t443 = extract<39:32>(v2247)
  t444 = extract<31:24>(v2247)
  t445 = extract<23:16>(v2247)
  t446 = extract<15:8>(v2247)
  t447 = extract<63:56>(v2058)
  t448 = extract<55:48>(v2058)
  t449 = extract<47:40>(v2058)
  t450 = extract<39:32>(v2058)
  t451 = extract<31:24>(v2058)
  t452 = extract<23:16>(v2058)
  t453 = extract<15:8>(v2058)
  t454 = extract<63:56>(v2053)
  t455 = extract<55:48>(v2053)
  t456 = extract<47:40>(v2053)
  t457 = extract<39:32>(v2053)
  t458 = extract<31:24>(v2053)
  t459 = extract<23:16>(v2053)
  t460 = extract<15:8>(v2053)
  t461 = extract<63:56>(v2057)
  t462 = extract<55:48>(v2057)
  t463 = extract<47:40>(v2057)
  t464 = extract<39:32>(v2057)
  t465 = extract<31:24>(v2057)
  t466 = extract<23:16>(v2057)
  t467 = extract<15:8>(v2057)
  t468 = (v2850 - v2833)
  t469 = (extract<31:0>(v2841) + zext<?>(v2859))
  t470 = extract<63:56>(v2881)
  t471 = extract<55:48>(v2881)
  t472 = extract<47:40>(v2881)
  t473 = extract<39:32>(v2881)
  t474 = extract<31:24>(v2881)
  t475 = extract<23:16>(v2881)
  t476 = extract<15:8>(v2881)
  t477 = extract<63:56>(v3042)
  t478 = extract<55:48>(v3042)
  t479 = extract<47:40>(v3042)
  t480 = extract<39:32>(v3042)
  t481 = extract<31:24>(v3042)
  t482 = extract<23:16>(v3042)
  t483 = extract<15:8>(v3042)
  t484 = extract<63:56>(v3155)
  t485 = extract<55:48>(v3155)
  t486 = extract<47:40>(v3155)
  t487 = extract<39:32>(v3155)
  t488 = extract<31:24>(v3155)
  t489 = extract<23:16>(v3155)
  t490 = extract<15:8>(v3155)
  t491 = extract<63:56>(v3313)
  t492 = extract<55:48>(v3313)
  t493 = extract<47:40>(v3313)
  t494 = extract<39:32>(v3313)
  t495 = extract<31:24>(v3313)
  t496 = extract<23:16>(v3313)
  t497 = extract<15:8>(v3313)
  t498 = extract<63:56>(v3328)
  t499 = extract<55:48>(v3328)
  t500 = extract<47:40>(v3328)
  t501 = extract<39:32>(v3328)
  t502 = extract<31:24>(v3328)
  t503 = extract<23:16>(v3328)
  t504 = extract<15:8>(v3328)
  t505 = extract<31:0>(v3461)
  t506 = (v4436 - v4443)
  t507 = (v4546 - v4553)
  t508 = ((v4568 == 1) ? 0x1 : 0x0)
  t509 = extract<63:56>(v2839)
  t510 = extract<55:48>(v2839)
  t511 = extract<47:40>(v2839)
  t512 = extract<39:32>(v2839)
  t513 = extract<31:24>(v2839)
  t514 = extract<23:16>(v2839)
  t515 = extract<15:8>(v2839)
  t516 = extract<31:0>(v4482)
  t517 = (v4668 - v4675)
  t518 = extract<31:0>(v4712)
  t519 = ((v4697 == 1) ? 0x1 : 0x0)
  t520 = extract<63:56>(v4775)
  t521 = extract<55:48>(v4775)
  t522 = extract<47:40>(v4775)
  t523 = extract<39:32>(v4775)
  t524 = extract<31:24>(v4775)
  t525 = extract<23:16>(v4775)
  t526 = extract<15:8>(v4775)
  t527 = ((((v4465 == 1) ? 0x1 : 0x0) & ((v4568 == 1) ? 0x1 : 0x0)) & 0x1)
  t528 = zext<?>(v4901)
  t529 = extract<31:24>(v4902)
  t530 = extract<23:16>(v4902)
  t531 = extract<15:8>(v4902)
  t532 = (v4902 & v4714)
  t533 = extract<63:56>(v4913)
  t534 = extract<55:48>(v4913)
  t535 = extract<47:40>(v4913)
  t536 = extract<39:32>(v4913)
  t537 = extract<31:24>(v4912)
  t538 = extract<23:16>(v4912)
  t539 = extract<15:8>(v4912)
  t540 = extract<63:56>(v4970)
  t541 = extract<55:48>(v4970)
  t542 = extract<47:40>(v4970)
  t543 = extract<39:32>(v4970)
  t544 = extract<31:24>(v4970)
  t545 = extract<23:16>(v4970)
  t546 = extract<15:8>(v4970)
  t547 = extract<63:56>(v5342)
  t548 = extract<55:48>(v5342)
  t549 = extract<47:40>(v5342)
  t550 = extract<39:32>(v5342)
  t551 = extract<31:24>(v5342)
  t552 = extract<23:16>(v5342)
  t553 = extract<15:8>(v5342)
  t554 = extract<63:56>(v5371)
  t555 = extract<55:48>(v5371)
  t556 = extract<47:40>(v5371)
  t557 = extract<39:32>(v5371)
  t558 = extract<31:24>(v5371)
  t559 = extract<23:16>(v5371)
  t560 = extract<15:8>(v5371)
  t561 = extract<63:56>(v5598)
  t562 = extract<55:48>(v5598)
  t563 = extract<47:40>(v5598)
  t564 = extract<39:32>(v5598)
  t565 = extract<31:24>(v5598)
  t566 = extract<23:16>(v5598)
  t567 = extract<15:8>(v5598)
  t568 = extract<63:56>(v5611)
  t569 = extract<55:48>(v5611)
  t570 = extract<47:40>(v5611)
  t571 = extract<39:32>(v5611)
  t572 = extract<31:24>(v5611)
  t573 = extract<23:16>(v5611)
  t574 = extract<15:8>(v5611)
  t575 = extract<63:56>(v5628)
  t576 = extract<55:48>(v5628)
  t577 = extract<47:40>(v5628)
  t578 = extract<39:32>(v5628)
  t579 = extract<31:24>(v5628)
  t580 = extract<23:16>(v5628)
  t581 = extract<15:8>(v5628)
  t582 = extract<63:56>(v5641)
  t583 = extract<55:48>(v5641)
  t584 = extract<47:40>(v5641)
  t585 = extract<39:32>(v5641)
  t586 = extract<31:24>(v5641)
  t587 = extract<23:16>(v5641)
  t588 = extract<15:8>(v5641)
  t589 = extract<7:0>(v5641)
  t590 = extract<31:0>(v5641)
  t591 = extract<63:56>(v5626)
  t592 = extract<55:48>(v5626)
  t593 = extract<47:40>(v5626)
  t594 = extract<39:32>(v5626)
  t595 = extract<31:24>(v5626)
  t596 = extract<23:16>(v5626)
  t597 = extract<15:8>(v5626)
  t598 = extract<63:56>(v5912)
  t599 = extract<55:48>(v5912)
  t600 = extract<47:40>(v5912)
  t601 = extract<39:32>(v5912)
  t602 = extract<31:24>(v5912)
  t603 = extract<23:16>(v5912)
  t604 = extract<15:8>(v5912)
  t605 = extract<63:56>(v6423)
  t606 = extract<55:48>(v6423)
  t607 = extract<47:40>(v6423)
  t608 = extract<39:32>(v6423)
  t609 = extract<31:24>(v6423)
  t610 = extract<23:16>(v6423)
  t611 = extract<15:8>(v6423)
  t612 = extract<63:56>(v6431)
  t613 = extract<55:48>(v6431)
  t614 = extract<47:40>(v6431)
  t615 = extract<39:32>(v6431)
  t616 = extract<31:24>(v6431)
  t617 = extract<23:16>(v6431)
  t618 = extract<15:8>(v6431)
  t619 = extract<63:56>(v6551)
  t620 = extract<55:48>(v6551)
  t621 = extract<47:40>(v6551)
  t622 = extract<39:32>(v6551)
  t623 = extract<31:24>(v6551)
  t624 = extract<23:16>(v6551)
  t625 = extract<15:8>(v6551)
  t626 = extract<63:56>(v6628)
  t627 = extract<55:48>(v6628)
  t628 = extract<47:40>(v6628)
  t629 = extract<39:32>(v6628)
  t630 = extract<31:24>(v6628)
  t631 = extract<23:16>(v6628)
  t632 = extract<15:8>(v6628)
  t633 = extract<63:56>(v6807)
  t634 = extract<55:48>(v6807)
  t635 = extract<47:40>(v6807)
  t636 = extract<39:32>(v6807)
  t637 = extract<31:24>(v6807)
  t638 = extract<23:16>(v6807)
  t639 = extract<15:8>(v6807)
  t640 = extract<63:56>(v6906)
  t641 = extract<55:48>(v6906)
  t642 = extract<47:40>(v6906)
  t643 = extract<39:32>(v6906)
  t644 = extract<31:24>(v6906)
  t645 = extract<23:16>(v6906)
  t646 = extract<15:8>(v6906)
  t647 = extract<31:0>(v7326)
  t648 = extract<31:0>(v7382)
  t649 = (extract<31:0>(v7390) + extract<31:0>(v7421))
  t650 = extract<31:0>(v7436)
  t651 = extract<31:0>(v7499)
  t652 = extract<31:0>(v7510)
  t653 = ((((v4697 == 1) ? 0x1 : 0x0) & 0x1) & ((v4568 == 1) ? 0x1 : 0x0))
  t654 = zext<?>(v7622)
  t655 = (extract<31:0>(v7626) & v7623)
  t656 = extract<7:0>(v7796)
  t657 = extract<31:24>(v7756)
  t658 = extract<23:16>(v7756)
  t659 = extract<15:8>(v7756)
  t660 = extract<7:0>(v7756)
  t661 = extract<31:0>(v7756)
  t662 = extract<15:8>(v7814)
  t663 = extract<7:0>(v7814)
  t664 = extract<15:0>(v7814)
  t665 = extract<63:56>(v8702)
  t666 = extract<55:48>(v8702)
  t667 = extract<47:40>(v8702)
  t668 = extract<39:32>(v8702)
  t669 = extract<31:24>(v8702)
  t670 = extract<23:16>(v8702)
  t671 = extract<15:8>(v8702)
  t672 = extract<63:56>(v8706)
  t673 = extract<55:48>(v8706)
  t674 = extract<47:40>(v8706)
  t675 = extract<39:32>(v8706)
  t676 = extract<31:24>(v8706)
  t677 = extract<23:16>(v8706)
  t678 = extract<15:8>(v8706)
  t679 = extract<63:56>(v8722)
  t680 = extract<55:48>(v8722)
  t681 = extract<47:40>(v8722)
  t682 = extract<39:32>(v8722)
  t683 = extract<31:24>(v8722)
  t684 = extract<23:16>(v8722)
  t685 = extract<15:8>(v8722)
  t686 = extract<63:56>(v8680)
  t687 = extract<55:48>(v8680)
  t688 = extract<47:40>(v8680)
  t689 = extract<39:32>(v8680)
  t690 = extract<31:24>(v8680)
  t691 = extract<23:16>(v8680)
  t692 = extract<15:8>(v8680)
  t693 = extract<63:56>(v8714)
  t694 = extract<55:48>(v8714)
  t695 = extract<47:40>(v8714)
  t696 = extract<39:32>(v8714)
  t697 = extract<31:24>(v8714)
  t698 = extract<23:16>(v8714)
  t699 = extract<15:8>(v8714)
  t700 = extract<63:56>(v8879)
  t701 = extract<55:48>(v8879)
  t702 = extract<47:40>(v8879)
  t703 = extract<39:32>(v8879)
  t704 = extract<31:24>(v8879)
  t705 = extract<23:16>(v8879)
  t706 = extract<15:8>(v8879)
  t707 = extract<63:56>(v8686)
  t708 = extract<55:48>(v8686)
  t709 = extract<47:40>(v8686)
  t710 = extract<39:32>(v8686)
  t711 = extract<31:24>(v8686)
  t712 = extract<23:16>(v8686)
  t713 = extract<15:8>(v8686)
  t714 = extract<63:56>(v8876)
  t715 = extract<55:48>(v8876)
  t716 = extract<47:40>(v8876)
  t717 = extract<39:32>(v8876)
  t718 = extract<31:24>(v8876)
  t719 = extract<23:16>(v8876)
  t720 = extract<15:8>(v8876)
  t721 = extract<63:56>(v8694)
  t722 = extract<55:48>(v8694)
  t723 = extract<47:40>(v8694)
  t724 = extract<39:32>(v8694)
  t725 = extract<31:24>(v8694)
  t726 = extract<23:16>(v8694)
  t727 = extract<15:8>(v8694)
  t728 = extract<63:56>(v8891)
  t729 = extract<55:48>(v8891)
  t730 = extract<47:40>(v8891)
  t731 = extract<39:32>(v8891)
  t732 = extract<31:24>(v8891)
  t733 = extract<23:16>(v8891)
  t734 = extract<15:8>(v8891)
  t735 = extract<63:56>(v8888)
  t736 = extract<55:48>(v8888)
  t737 = extract<47:40>(v8888)
  t738 = extract<39:32>(v8888)
  t739 = extract<31:24>(v8888)
  t740 = extract<23:16>(v8888)
  t741 = extract<15:8>(v8888)
  t742 = extract<63:56>(v9083)
  t743 = extract<55:48>(v9083)
  t744 = extract<47:40>(v9083)
  t745 = extract<39:32>(v9083)
  t746 = extract<31:24>(v9083)
  t747 = extract<23:16>(v9083)
  t748 = extract<15:8>(v9083)
  t749 = extract<63:56>(v8882)
  t750 = extract<55:48>(v8882)
  t751 = extract<47:40>(v8882)
  t752 = extract<39:32>(v8882)
  t753 = extract<31:24>(v8882)
  t754 = extract<23:16>(v8882)
  t755 = extract<15:8>(v8882)
  t756 = extract<63:56>(v8726)
  t757 = extract<55:48>(v8726)
  t758 = extract<47:40>(v8726)
  t759 = extract<39:32>(v8726)
  t760 = extract<31:24>(v8726)
  t761 = extract<23:16>(v8726)
  t762 = extract<15:8>(v8726)
  t763 = extract<63:56>(v8736)
  t764 = extract<55:48>(v8736)
  t765 = extract<47:40>(v8736)
  t766 = extract<39:32>(v8736)
  t767 = extract<31:24>(v8736)
  t768 = extract<23:16>(v8736)
  t769 = extract<15:8>(v8736)
  t770 = extract<63:56>(v12349)
  t771 = extract<55:48>(v12349)
  t772 = extract<47:40>(v12349)
  t773 = extract<39:32>(v12349)
  t774 = extract<31:24>(v12349)
  t775 = extract<23:16>(v12349)
  t776 = extract<15:8>(v12349)
  t777 = extract<63:56>(v12438)
  t778 = extract<55:48>(v12438)
  t779 = extract<47:40>(v12438)
  t780 = extract<39:32>(v12438)
  t781 = extract<31:24>(v12438)
  t782 = extract<23:16>(v12438)
  t783 = extract<15:8>(v12438)
  t784 = extract<63:56>(v12620)
  t785 = extract<55:48>(v12620)
  t786 = extract<47:40>(v12620)
  t787 = extract<39:32>(v12620)
  t788 = extract<31:24>(v12620)
  t789 = extract<23:16>(v12620)
  t790 = extract<15:8>(v12620)
  t791 = extract<31:0>(v12751)
  t792 = (v12809 >> 0x8)
  t793 = (v12812 + 0xffb17b8f)
  t794 = extract<31:0>(v12778)
  t795 = (v12990 >> 0x8)
  t796 = (v12993 + 0xffb17b8f)
  t797 = extract<31:0>(v13307)
  t798 = extract<31:0>(v13463)
  t799 = extract<31:0>(v13517)
  t800 = extract<31:0>(v13675)
  t801 = (v13682 + 0xe274942f)
  t802 = extract<31:0>(v13792)
  t803 = (v13799 + 0xe274942f)
  t804 = extract<63:56>(v15462)
  t805 = extract<55:48>(v15462)
  t806 = extract<47:40>(v15462)
  t807 = extract<39:32>(v15462)
  t808 = extract<31:24>(v15462)
  t809 = extract<23:16>(v15462)
  t810 = extract<15:8>(v15462)
  t811 = extract<63:56>(v15493)
  t812 = extract<55:48>(v15493)
  t813 = extract<47:40>(v15493)
  t814 = extract<39:32>(v15493)
  t815 = extract<31:24>(v15493)
  t816 = extract<23:16>(v15493)
  t817 = extract<15:8>(v15493)
  t818 = extract<63:56>(v15558)
  t819 = extract<55:48>(v15558)
  t820 = extract<47:40>(v15558)
  t821 = extract<39:32>(v15558)
  t822 = extract<31:24>(v15558)
  t823 = extract<23:16>(v15558)
  t824 = extract<15:8>(v15558)
  t825 = extract<63:56>(v15489)
  t826 = extract<55:48>(v15489)
  t827 = extract<47:40>(v15489)
  t828 = extract<39:32>(v15489)
  t829 = extract<31:24>(v15489)
  t830 = extract<23:16>(v15489)
  t831 = extract<15:8>(v15489)
  t832 = extract<31:0>(v15655)
  t833 = (v15664 | 0xff)
  t834 = (extract<31:0>(v15655) - v15667)
  t835 = (v15675 + 0xff)
  t836 = extract<63:56>(v15709)
  t837 = extract<55:48>(v15709)
  t838 = extract<47:40>(v15709)
  t839 = extract<39:32>(v15709)
  t840 = extract<31:24>(v15709)
  t841 = extract<23:16>(v15709)
  t842 = extract<15:8>(v15709)
  t843 = extract<63:56>(v16061)
  t844 = extract<55:48>(v16061)
  t845 = extract<47:40>(v16061)
  t846 = extract<39:32>(v16061)
  t847 = extract<31:24>(v16061)
  t848 = extract<23:16>(v16061)
  t849 = extract<15:8>(v16061)
  t850 = extract<63:56>(v16095)
  t851 = extract<55:48>(v16095)
  t852 = extract<47:40>(v16095)
  t853 = extract<39:32>(v16095)
  t854 = extract<31:24>(v16095)
  t855 = extract<23:16>(v16095)
  t856 = extract<15:8>(v16095)
  t857 = extract<63:56>(v16140)
  t858 = extract<55:48>(v16140)
  t859 = extract<47:40>(v16140)
  t860 = extract<39:32>(v16140)
  t861 = extract<31:24>(v16140)
  t862 = extract<23:16>(v16140)
  t863 = extract<15:8>(v16140)
  t864 = extract<63:56>(v16170)
  t865 = extract<55:48>(v16170)
  t866 = extract<47:40>(v16170)
  t867 = extract<39:32>(v16170)
  t868 = extract<31:24>(v16170)
  t869 = extract<23:16>(v16170)
  t870 = extract<15:8>(v16170)
  t871 = extract<63:56>(v17775)
  t872 = extract<55:48>(v17775)
  t873 = extract<47:40>(v17775)
  t874 = extract<39:32>(v17775)
  t875 = extract<31:24>(v17775)
  t876 = extract<23:16>(v17775)
  t877 = extract<15:8>(v17775)
  t878 = extract<63:56>(v17812)
  t879 = extract<55:48>(v17812)
  t880 = extract<47:40>(v17812)
  t881 = extract<39:32>(v17812)
  t882 = extract<31:24>(v17812)
  t883 = extract<23:16>(v17812)
  t884 = extract<15:8>(v17812)
  t885 = extract<63:56>(v17838)
  t886 = extract<55:48>(v17838)
  t887 = extract<47:40>(v17838)
  t888 = extract<39:32>(v17838)
  t889 = extract<31:24>(v17838)
  t890 = extract<23:16>(v17838)
  t891 = extract<15:8>(v17838)
  t892 = extract<63:56>(v17966)
  t893 = extract<55:48>(v17966)
  t894 = extract<47:40>(v17966)
  t895 = extract<39:32>(v17966)
  t896 = extract<31:24>(v17966)
  t897 = extract<23:16>(v17966)
  t898 = extract<15:8>(v17966)
  t899 = extract<63:56>(v18965)
  t900 = extract<55:48>(v18965)
  t901 = extract<47:40>(v18965)
  t902 = extract<39:32>(v18965)
  t903 = extract<31:24>(v18965)
  t904 = extract<23:16>(v18965)
  t905 = extract<15:8>(v18965)
  t906 = (0x28621cbf * extract<31:0>(v18877))
  t907 = (v19233 & 0x7fff)
  t908 = extract<31:0>((v19234 + v19252))
  t909 = (v19254 & 0x7fff)
  t910 = (v19233 >> 0xf)
  t911 = (v19276 & 0x7fff)
  t912 = (extract<15:0>(v19244) - extract<15:0>(v19257))
  t913 = (0x9d08 + extract<31:0>(v19309))
  t914 = (v19276 + v19311)
  t915 = (0x7fff & v19320)
  t916 = (v19320 << 0xf)
  t917 = (v19337 | v19257)
  t918 = (v19233 >> 0x1e)
  t919 = (extract<15:0>(v19286) - extract<15:0>(v19329))
  t920 = (v19311 & 0x7fff)
  t921 = ((((((~(v19303) & ~(v19307)) == 1) ? 0x1 : 0x0) & ((v19393 == 1) ? 0x1 : 0x0)) | (((~(v19380) & ~(v19384)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v19362) + 0x1))
  t922 = zext<?>(v19419)
  t923 = (v19420 << 0x1e)
  t924 = (v19345 & 0x3fffffff)
  t925 = (v19431 | v19423)
  t926 = extract<63:56>(v18910)
  t927 = extract<55:48>(v18910)
  t928 = extract<47:40>(v18910)
  t929 = extract<39:32>(v18910)
  t930 = extract<31:24>(v18910)
  t931 = extract<23:16>(v18910)
  t932 = extract<15:8>(v18910)
  t933 = extract<63:56>(v19737)
  t934 = extract<55:48>(v19737)
  t935 = extract<47:40>(v19737)
  t936 = extract<39:32>(v19737)
  t937 = extract<31:24>(v19737)
  t938 = extract<23:16>(v19737)
  t939 = extract<15:8>(v19737)
  t940 = extract<63:56>(v19037)
  t941 = extract<55:48>(v19037)
  t942 = extract<47:40>(v19037)
  t943 = extract<39:32>(v19037)
  t944 = extract<31:24>(v19037)
  t945 = extract<23:16>(v19037)
  t946 = extract<15:8>(v19037)
  t947 = extract<63:56>(v19142)
  t948 = extract<55:48>(v19142)
  t949 = extract<47:40>(v19142)
  t950 = extract<39:32>(v19142)
  t951 = extract<31:24>(v19142)
  t952 = extract<23:16>(v19142)
  t953 = extract<15:8>(v19142)
  t954 = extract<63:56>(v19208)
  t955 = extract<55:48>(v19208)
  t956 = extract<47:40>(v19208)
  t957 = extract<39:32>(v19208)
  t958 = extract<31:24>(v19208)
  t959 = extract<23:16>(v19208)
  t960 = extract<15:8>(v19208)
  t961 = extract<63:56>(v19794)
  t962 = extract<55:48>(v19794)
  t963 = extract<47:40>(v19794)
  t964 = extract<39:32>(v19794)
  t965 = extract<31:24>(v19794)
  t966 = extract<23:16>(v19794)
  t967 = extract<15:8>(v19794)
  t968 = extract<31:0>(v20127)
  t969 = extract<31:0>(v20199)
  t970 = extract<31:0>((v20188 + v20210))
  t971 = extract<31:24>((v20188 + v20210))
  t972 = extract<23:16>((v20188 + v20210))
  t973 = extract<15:8>((v20188 + v20210))
  t974 = extract<31:0>(v20264)
  t975 = extract<31:0>(v20364)
  t976 = extract<31:0>(v20408)
  t977 = extract<31:0>(v20419)
  t978 = extract<63:56>(v20583)
  t979 = extract<55:48>(v20583)
  t980 = extract<47:40>(v20583)
  t981 = extract<39:32>(v20583)
  t982 = extract<31:24>(v20583)
  t983 = extract<23:16>(v20583)
  t984 = extract<15:8>(v20583)
  t985 = extract<7:0>(v20919)
  t986 = extract<31:24>(v20905)
  t987 = extract<23:16>(v20905)
  t988 = extract<15:8>(v20905)
  t989 = extract<7:0>(v20905)
  t990 = extract<31:0>(v20905)
  t991 = extract<15:8>(v20937)
  t992 = extract<7:0>(v20937)
  t993 = extract<15:0>(v20937)
  t994 = extract<31:0>(v20961)
  t995 = extract<31:0>((v20966 + v20500))
  t996 = extract<31:0>(v20317)
  t997 = extract<63:56>(v21722)
  t998 = extract<55:48>(v21722)
  t999 = extract<47:40>(v21722)
  t1000 = extract<39:32>(v21722)
  t1001 = extract<31:24>(v21722)
  t1002 = extract<23:16>(v21722)
  t1003 = extract<15:8>(v21722)
  t1004 = extract<63:56>(v21726)
  t1005 = extract<55:48>(v21726)
  t1006 = extract<47:40>(v21726)
  t1007 = extract<39:32>(v21726)
  t1008 = extract<31:24>(v21726)
  t1009 = extract<23:16>(v21726)
  t1010 = extract<15:8>(v21726)
  t1011 = extract<63:56>(v21746)
  t1012 = extract<55:48>(v21746)
  t1013 = extract<47:40>(v21746)
  t1014 = extract<39:32>(v21746)
  t1015 = extract<31:24>(v21746)
  t1016 = extract<23:16>(v21746)
  t1017 = extract<15:8>(v21746)
  t1018 = extract<63:56>(v21742)
  t1019 = extract<55:48>(v21742)
  t1020 = extract<47:40>(v21742)
  t1021 = extract<39:32>(v21742)
  t1022 = extract<31:24>(v21742)
  t1023 = extract<23:16>(v21742)
  t1024 = extract<15:8>(v21742)
  t1025 = extract<63:56>(v21700)
  t1026 = extract<55:48>(v21700)
  t1027 = extract<47:40>(v21700)
  t1028 = extract<39:32>(v21700)
  t1029 = extract<31:24>(v21700)
  t1030 = extract<23:16>(v21700)
  t1031 = extract<15:8>(v21700)
  t1032 = extract<63:56>(v21756)
  t1033 = extract<55:48>(v21756)
  t1034 = extract<47:40>(v21756)
  t1035 = extract<39:32>(v21756)
  t1036 = extract<31:24>(v21756)
  t1037 = extract<23:16>(v21756)
  t1038 = extract<15:8>(v21756)
  t1039 = extract<63:56>(v21734)
  t1040 = extract<55:48>(v21734)
  t1041 = extract<47:40>(v21734)
  t1042 = extract<39:32>(v21734)
  t1043 = extract<31:24>(v21734)
  t1044 = extract<23:16>(v21734)
  t1045 = extract<15:8>(v21734)
  t1046 = extract<63:56>(v21944)
  t1047 = extract<55:48>(v21944)
  t1048 = extract<47:40>(v21944)
  t1049 = extract<39:32>(v21944)
  t1050 = extract<31:24>(v21944)
  t1051 = extract<23:16>(v21944)
  t1052 = extract<15:8>(v21944)
  t1053 = extract<63:56>(v21969)
  t1054 = extract<55:48>(v21969)
  t1055 = extract<47:40>(v21969)
  t1056 = extract<39:32>(v21969)
  t1057 = extract<31:24>(v21969)
  t1058 = extract<23:16>(v21969)
  t1059 = extract<15:8>(v21969)
  t1060 = extract<63:56>(v21995)
  t1061 = extract<55:48>(v21995)
  t1062 = extract<47:40>(v21995)
  t1063 = extract<39:32>(v21995)
  t1064 = extract<31:24>(v21995)
  t1065 = extract<23:16>(v21995)
  t1066 = extract<15:8>(v21995)
  t1067 = extract<63:56>(v22028)
  t1068 = extract<55:48>(v22028)
  t1069 = extract<47:40>(v22028)
  t1070 = extract<39:32>(v22028)
  t1071 = extract<31:24>(v22028)
  t1072 = extract<23:16>(v22028)
  t1073 = extract<15:8>(v22028)
  t1074 = extract<63:56>(v22022)
  t1075 = extract<55:48>(v22022)
  t1076 = extract<47:40>(v22022)
  t1077 = extract<39:32>(v22022)
  t1078 = extract<31:24>(v22022)
  t1079 = extract<23:16>(v22022)
  t1080 = extract<15:8>(v22022)
  t1081 = extract<63:56>(v21716)
  t1082 = extract<55:48>(v21716)
  t1083 = extract<47:40>(v21716)
  t1084 = extract<39:32>(v21716)
  t1085 = extract<31:24>(v21716)
  t1086 = extract<23:16>(v21716)
  t1087 = extract<15:8>(v21716)
  t1088 = extract<63:56>(v22043)
  t1089 = extract<55:48>(v22043)
  t1090 = extract<47:40>(v22043)
  t1091 = extract<39:32>(v22043)
  t1092 = extract<31:24>(v22043)
  t1093 = extract<23:16>(v22043)
  t1094 = extract<15:8>(v22043)
  t1095 = extract<63:56>(v22040)
  t1096 = extract<55:48>(v22040)
  t1097 = extract<47:40>(v22040)
  t1098 = extract<39:32>(v22040)
  t1099 = extract<31:24>(v22040)
  t1100 = extract<23:16>(v22040)
  t1101 = extract<15:8>(v22040)
  t1102 = extract<63:56>(v22235)
  t1103 = extract<55:48>(v22235)
  t1104 = extract<47:40>(v22235)
  t1105 = extract<39:32>(v22235)
  t1106 = extract<31:24>(v22235)
  t1107 = extract<23:16>(v22235)
  t1108 = extract<15:8>(v22235)
  t1109 = extract<63:56>(v22031)
  t1110 = extract<55:48>(v22031)
  t1111 = extract<47:40>(v22031)
  t1112 = extract<39:32>(v22031)
  t1113 = extract<31:24>(v22031)
  t1114 = extract<23:16>(v22031)
  t1115 = extract<15:8>(v22031)
  t1116 = extract<63:56>(v22037)
  t1117 = extract<55:48>(v22037)
  t1118 = extract<47:40>(v22037)
  t1119 = extract<39:32>(v22037)
  t1120 = extract<31:24>(v22037)
  t1121 = extract<23:16>(v22037)
  t1122 = extract<15:8>(v22037)
  t1123 = extract<63:56>(v22025)
  t1124 = extract<55:48>(v22025)
  t1125 = extract<47:40>(v22025)
  t1126 = extract<39:32>(v22025)
  t1127 = extract<31:24>(v22025)
  t1128 = extract<23:16>(v22025)
  t1129 = extract<15:8>(v22025)
  t1130 = extract<63:56>(v22819)
  t1131 = extract<55:48>(v22819)
  t1132 = extract<47:40>(v22819)
  t1133 = extract<39:32>(v22819)
  t1134 = extract<31:24>(v22819)
  t1135 = extract<23:16>(v22819)
  t1136 = extract<15:8>(v22819)
  t1137 = extract<63:56>(v22994)
  t1138 = extract<55:48>(v22994)
  t1139 = extract<47:40>(v22994)
  t1140 = extract<39:32>(v22994)
  t1141 = extract<31:24>(v22994)
  t1142 = extract<23:16>(v22994)
  t1143 = extract<15:8>(v22994)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18150a09c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180eab712: mov rbp, rsp
    rbp = v2809;

    // 0x180eab71c: mov rdx, qword ptr [r12 + 0x178]
    rdx = v2057;

    // 0x180eab729: lea rcx, [rdx + rax]
    rcx = t1;

    // 0x180eab72d: mov rsi, rdx
    rsi = v2831;

    // 0x180eab730: mov r14, rdx
    r14 = v2831;

    // 0x180eab733: shr rsi, 0x28
    rsi = t2;

    // 0x180eab741: and rdx, rcx
    rdx = t3;

    // 0x180eab747: adc esi, 0
    rsi = t4;

    // 0x180eab74a: shl rsi, 0x28
    rsi = t5;

    // 0x180eab74e: or rsi, rdx
    rsi = t6;

    // 0x180eab751: mov rdi, rsi
    rdi = v2881;

    // 0x180eab758: mov r15, qword ptr [r12 + 0x1b0]
    r15 = v2770;

    // 0x180eab7cd: mov r8, rdx
    r8 = v3028;

    // 0x180eab7d0: mov rsi, rdx
    rsi = v3028;

    // 0x180eab7d3: sub r8, rdi
    r8 = t7;

    // 0x180eab7d6: imul r8, rax
    r8 = v3034;

    // 0x180eab82a: mov rcx, r14
    rcx = v2839;

    // 0x180eab82d: sub rcx, rdx
    rcx = t8;

    // 0x180eab830: add rcx, rax
    rcx = t9;

    // 0x180eab83d: add rax, rcx
    rax = t10;

    // 0x180eab840: mov r10, rax
    r10 = v3136;

    // 0x180eab850: mov rdx, qword ptr [r12 + 0x138]
    rdx = v2053;

    // 0x180eab85f: sub rdx, rsi
    rdx = t11;

    // 0x180eab862: add rdx, rax
    rdx = t12;

    // 0x180eab865: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x180eab877: mov rdi, rax
    rdi = v3184;

    // 0x180eab87a: mov r9, rax
    r9 = v3184;

    // 0x180eab87d: xor rdi, rsi
    rdi = v3186;

    // 0x180eab884: mov rcx, rdi
    rcx = v3199;

    // 0x180eab88b: mov rax, rdi
    rax = v3199;

    // 0x180eab89f: add rcx, rdx
    rcx = t13;

    // 0x180eab8a2: mov r11, rcx
    r11 = v3230;

    // 0x180eab8b6: mov rsi, r9
    rsi = v3190;

    // 0x180eab8b9: xor rsi, rdx
    rsi = v3251;

    // 0x180eab8c0: mov rcx, rsi
    rcx = v3262;

    // 0x180eab8c7: mov rdi, rsi
    rdi = v3262;

    // 0x180eab8df: imul r10, r8
    r10 = v3144;

    // 0x180eab8e7: imul r11, r8
    r11 = v3238;

    // 0x180eab904: mov r8, rdx
    r8 = v3367;

    // 0x180eab915: mov rsi, r9
    rsi = v3190;

    // 0x180eab91f: xor rsi, rdx
    rsi = v3382;

    // 0x180eab926: mov rcx, rsi
    rcx = v3404;

    // 0x180eab92d: mov rdi, rsi
    rdi = v3404;

    // 0x180eab94e: sete bl
    rbx = t14;

    // 0x180eab95e: mov rsi, r9
    rsi = v3190;

    // 0x180eab961: xor rsi, rdx
    rsi = v3467;

    // 0x180eab968: mov rcx, rsi
    rcx = v3478;

    // 0x180eab96f: mov rdi, rsi
    rdi = v3478;

    // 0x180eab983: mov eax, ebx
    rax = t15;

    // 0x180eab985: and al, r8b
    rax = t16;

    // 0x180eab99f: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;

    // 0x180eab9b1: mov rdi, rcx
    rdi = v3563;

    // 0x180eab9b4: mov r10, rcx
    r10 = v3563;

    // 0x180eab9be: mov rcx, rdi
    rcx = v3578;

    // 0x180eab9c5: mov rdx, rdi
    rdx = v3578;

    // 0x180eab9e0: mov rdi, r10
    rdi = v3569;

    // 0x180eab9ea: mov rcx, rdi
    rcx = v3629;

    // 0x180eab9f1: mov r8, rdi
    r8 = v3629;

    // 0x180eaba27: mov r8, r10
    r8 = v3569;

    // 0x180eaba31: mov rcx, r8
    rcx = v3708;

    // 0x180eaba38: mov r9, r8
    r9 = v3708;

    // 0x180eaba66: mov r8, r10
    r8 = v3569;

    // 0x180eaba70: mov rcx, r8
    rcx = v3778;

    // 0x180eaba77: mov r9, r8
    r9 = v3778;

    // 0x180eabab0: mov rax, r10
    rax = v3569;

    // 0x180eabab3: mov r8, r10
    r8 = v3569;

    // 0x180eababd: mov rcx, r8
    rcx = v3873;

    // 0x180eabac4: mov rsi, r8
    rsi = v3873;

    // 0x180eabadf: mov rcx, r10
    rcx = v3911;

    // 0x180eabae6: mov rdx, r10
    rdx = v3911;

    // 0x180eabb36: mov rdi, rax
    rdi = v3862;

    // 0x180eabb40: mov rcx, rdi
    rcx = v4037;

    // 0x180eabb47: mov r8, rdi
    r8 = v4037;

    // 0x180eabb84: mov rcx, rax
    rcx = v4121;

    // 0x180eabb8b: mov r8, rax
    r8 = v4121;

    // 0x180eabbcb: mov rdi, r14
    rdi = v2839;

    // 0x180eabbce: xor rdi, rsi
    rdi = t17;

    // 0x180eabbd1: imul rdi, rsi
    rdi = t18;

    // 0x180eabbd5: mov rcx, rdi
    rcx = v4223;

    // 0x180eabbd8: shr rcx, 0x3c
    rcx = t19;

    // 0x180eabbdc: mov rdx, rdi
    rdx = v4223;

    // 0x180eabbdf: shr rdx, 0x20
    rdx = t20;

    // 0x180eabbe3: shr rdx, cl
    rdx = t21;

    // 0x180eabbe9: xor rdx, rdi
    rdx = t22;

    // 0x180eabbec: imul rdx, rsi
    rdx = t23;

    // 0x180eabbfa: mov rdi, r14
    rdi = v2839;

    // 0x180eabbfd: xor rdi, rsi
    rdi = t24;

    // 0x180eabc00: imul rdi, rsi
    rdi = t25;

    // 0x180eabc04: mov rcx, rdi
    rcx = v4281;

    // 0x180eabc07: shr rcx, 0x3c
    rcx = t26;

    // 0x180eabc0b: mov rax, rdi
    rax = v4281;

    // 0x180eabc0e: shr rax, 0x20
    rax = t27;

    // 0x180eabc12: shr rax, cl
    rax = t28;

    // 0x180eabc15: xor rax, rdi
    rax = t29;

    // 0x180eabc18: imul rax, rsi
    rax = t30;

    // 0x180eabc71: add rsi, r8
    rsi = v4409;

    // 0x180eabc74: imul rsi, rcx
    rsi = v4411;

    // 0x180eabc78: mov r13, rsi
    r13 = v4419;

    // 0x180eabc82: xor rdx, rax
    rdx = t31;

    // 0x180eabc96: setne dil
    rdi = t32;

    // 0x180eabca1: sete sil
    rsi = t33;

    // 0x180eabca5: mov r8, rsi
    r8 = v4480;

    // 0x180eabcb9: mov rsi, r14
    rsi = v2839;

    // 0x180eabcbc: xor rsi, rdx
    rsi = t34;

    // 0x180eabcbf: imul rsi, rdx
    rsi = t35;

    // 0x180eabcc3: mov rcx, rsi
    rcx = v4506;

    // 0x180eabcc6: shr rcx, 0x3c
    rcx = t36;

    // 0x180eabcca: mov rdi, rsi
    rdi = v4506;

    // 0x180eabccd: shr rdi, 0x20
    rdi = t37;

    // 0x180eabcd1: shr rdi, cl
    rdi = t38;

    // 0x180eabcd4: xor rdi, rsi
    rdi = t39;

    // 0x180eabcd7: imul rdi, rdx
    rdi = t40;

    // 0x180eabcdb: xor rdi, rax
    rdi = t41;

    // 0x180eabced: setne dl
    rdx = t42;

    // 0x180eabcf7: sete bl
    rbx = t43;

    // 0x180eabd07: mov rsi, r14
    rsi = v2839;

    // 0x180eabd11: xor rsi, rdx
    rsi = t44;

    // 0x180eabd14: imul rsi, rdx
    rsi = t45;

    // 0x180eabd18: mov rcx, rsi
    rcx = v4611;

    // 0x180eabd1b: shr rcx, 0x3c
    rcx = t46;

    // 0x180eabd1f: mov rdi, rsi
    rdi = v4611;

    // 0x180eabd22: shr rdi, 0x20
    rdi = t47;

    // 0x180eabd26: shr rdi, cl
    rdi = t48;

    // 0x180eabd29: xor rdi, rsi
    rdi = t49;

    // 0x180eabd2c: imul rdi, rdx
    rdi = t50;

    // 0x180eabd30: mov edx, r8d
    rdx = t51;

    // 0x180eabd33: and dl, bl
    rdx = t52;

    // 0x180eabd35: and dl, r15b
    rdx = t53;

    // 0x180eabd38: xor rdi, rax
    rdi = t54;

    // 0x180eabd4d: setne r8b
    r8 = t55;

    // 0x180eabd58: sete sil
    rsi = t56;

    // 0x180eabd5c: mov ebx, esi
    rbx = t57;

    // 0x180eabd6b: mov rdi, r14
    rdi = v2839;

    // 0x180eabd6e: xor rdi, rsi
    rdi = t58;

    // 0x180eabd71: imul rdi, rsi
    rdi = t59;

    // 0x180eabd75: mov rcx, rdi
    rcx = v4735;

    // 0x180eabd78: shr rcx, 0x3c
    rcx = t60;

    // 0x180eabd7c: mov r8, rdi
    r8 = v4735;

    // 0x180eabd7f: shr r8, 0x20
    r8 = t61;

    // 0x180eabd83: shr r8, cl
    r8 = t62;

    // 0x180eabd86: xor r8, rdi
    r8 = t63;

    // 0x180eabd89: imul r8, rsi
    r8 = t64;

    // 0x180eabd8d: xor r8, rax
    r8 = t65;

    // 0x180eabd90: mov r11, r8
    r11 = v4775;

    // 0x180eabdac: mov r8, rax
    r8 = v4795;

    // 0x180eabdb6: mov rcx, r8
    rcx = v4808;

    // 0x180eabdbd: mov rsi, r8
    rsi = v4808;

    // 0x180eabdd1: mov r10, rax
    r10 = v4795;

    // 0x180eabdd4: mov r14, rax
    r14 = v4795;

    // 0x180eabdde: mov rcx, r10
    rcx = v4850;

    // 0x180eabde5: mov rax, r10
    rax = v4850;

    // 0x180eabdfd: movzx ecx, dl
    rcx = t66;

    // 0x180eabe03: and ecx, ebx
    rcx = t67;

    // 0x180eabe0c: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4394;

    // 0x180eabe21: add rdx, r11
    rdx = t68;

    // 0x180eabe24: add rdx, rdi
    rdx = t69;

    // 0x180eabe27: imul rdx, rcx
    rdx = t70;

    // 0x180eabe2b: mov r13, rdx
    r13 = v4970;

    // 0x180eabe65: mov rsi, r14
    rsi = v4841;

    // 0x180eabe6f: mov rcx, rsi
    rcx = v5042;

    // 0x180eabe76: mov rdi, rsi
    rdi = v5042;

    // 0x180eabe9e: setne bl
    rbx = t71;

    // 0x180eabeae: mov rsi, r14
    rsi = v4841;

    // 0x180eabeb8: mov rcx, rsi
    rcx = v5125;

    // 0x180eabebf: mov rdi, rsi
    rdi = v5125;

    // 0x180eabed3: or bl, r8b
    rbx = t71;

    // 0x180eabef2: mov r10, qword ptr [r12 + 0x1a8]
    r10 = v2755;

    // 0x180eabf04: mov rdi, r10
    rdi = v5205;

    // 0x180eabf0e: mov rcx, rdi
    rcx = v5218;

    // 0x180eabf15: mov r8, rdi
    r8 = v5218;

    // 0x180eabf2c: mov r9, r10
    r9 = v5205;

    // 0x180eabf36: mov rcx, r9
    rcx = v5265;

    // 0x180eabf3d: mov r11, r9
    r11 = v5265;

    // 0x180eabf52: or bl, sil
    rbx = t71;

    // 0x180eabf58: mov r14, r12
    r14 = v2673;

    // 0x180eabf69: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4933;

    // 0x180eabf6d: sub rcx, r13
    rcx = t72;

    // 0x180eabf7e: add rdx, rcx
    rdx = t73;

    // 0x180eabf81: imul rdx, rax
    rdx = v5363;

    // 0x180eabfb3: mov rdi, r10
    rdi = v5205;

    // 0x180eabfbd: mov rcx, rdi
    rcx = v5438;

    // 0x180eabfc4: mov r9, rdi
    r9 = v5438;

    // 0x180eabff1: sete bl
    rbx = t74;

    // 0x180eabffe: mov rsi, r10
    rsi = v5205;

    // 0x180eac008: mov rcx, rsi
    rcx = v5528;

    // 0x180eac00f: mov rax, rsi
    rax = v5528;

    // 0x180eac019: mov rcx, r14
    rcx = v5318;

    // 0x180eac023: mov rdi, qword ptr [r14]
    rdi = v2710;

    // 0x180eac02a: mov rdi, qword ptr [r14 + 0x38]
    rdi = v2050;

    // 0x180eac02e: mov r11, qword ptr [r14 + 0x50]
    r11 = v2234;

    // 0x180eac039: mov r11, qword ptr [r14 + 0x78]
    r11 = v2048;

    // 0x180eac044: mov r11, qword ptr [r14 + 0x80]
    r11 = v2049;

    // 0x180eac052: mov r14, qword ptr [r14 + 0xa0]
    r14 = v2055;

    // 0x180eac059: mov r11, qword ptr [rcx + 0xb8]
    r11 = v2054;

    // 0x180eac060: mov r13, qword ptr [rcx + 0xc8]
    r13 = v2051;

    // 0x180eac06e: mov rdx, qword ptr [rcx + 0xf0]
    rdx = v2247;

    // 0x180eac098: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2881;

    // 0x180eac09c: mov r13, qword ptr [rbp - 0x30]
    r13 = v3042;

    // 0x180eac0ac: and bl, byte ptr [rbp - 0x14]
    rbx = t74;

    // 0x180eac0af: and bl, r12b
    rbx = t74;

    // 0x180eac0ed: mov rcx, r10
    rcx = v5780;

    // 0x180eac0f4: mov rsi, r10
    rsi = v5780;

    // 0x180eac105: mov r12, qword ptr [rbp - 0x48]
    r12 = v3313;

    // 0x180eac10d: mov r11, qword ptr [rbp - 0x50]
    r11 = v3328;

    // 0x180eac123: mov r10, qword ptr [rbp - 0x10]
    r10 = v5342;

    // 0x180eac127: lea rax, [r10 + rsi]
    rax = t75;

    // 0x180eac12b: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5371;

    // 0x180eac12f: sub rax, rdx
    rax = t76;

    // 0x180eac13c: add rsi, rax
    rsi = t77;

    // 0x180eac150: add rdx, rsi
    rdx = v5861;

    // 0x180eac15a: mov rax, r10
    rax = v5857;

    // 0x180eac15d: sub rax, rdx
    rax = t78;

    // 0x180eac16a: mov r9, r12
    r9 = v5826;

    // 0x180eac16d: xor r9, r8
    r9 = v5941;

    // 0x180eac174: mov rcx, r9
    rcx = v5952;

    // 0x180eac17b: mov rbx, r9
    rbx = v5952;

    // 0x180eac18f: add rdx, rax
    rdx = t79;

    // 0x180eac1a3: mov r9, r12
    r9 = v5826;

    // 0x180eac1a6: xor r9, r8
    r9 = v6002;

    // 0x180eac1ad: mov rcx, r9
    rcx = v6013;

    // 0x180eac1b4: mov rax, r9
    rax = v6013;

    // 0x180eac1d2: mov r11, r12
    r11 = v5826;

    // 0x180eac1d5: xor r11, r8
    r11 = v6060;

    // 0x180eac1dc: mov rcx, r11
    rcx = v6071;

    // 0x180eac1e3: mov r9, r11
    r9 = v6071;

    // 0x180eac211: mov r9, qword ptr [rbp - 0x58]
    r9 = v2901;

    // 0x180eac218: mov r13, qword ptr [rbp - 0x98]
    r13 = v3105;

    // 0x180eac22a: imul rdx, r9
    rdx = v5983;

    // 0x180eac23e: mov r9, r12
    r9 = v5826;

    // 0x180eac241: xor r9, r8
    r9 = v6175;

    // 0x180eac248: mov rcx, r9
    rcx = v6186;

    // 0x180eac24f: mov r11, r9
    r11 = v6186;

    // 0x180eac283: mov rbx, r8
    rbx = v6256;

    // 0x180eac290: mov r9, r12
    r9 = v5826;

    // 0x180eac293: xor r9, r8
    r9 = v6265;

    // 0x180eac29a: mov rcx, r9
    rcx = v6276;

    // 0x180eac2a1: mov r11, r9
    r11 = v6276;

    // 0x180eac2b5: add r11, r10
    r11 = t80;

    // 0x180eac2b8: sub r11, qword ptr [rbp - 0x28]
    r11 = t81;

    // 0x180eac2bc: sub r11, rsi
    r11 = v6331;

    // 0x180eac2bf: sub r11, rdx
    r11 = t82;

    // 0x180eac2cc: add rax, r11
    rax = t83;

    // 0x180eac2cf: mov rcx, qword ptr [rbp - 0x138]
    rcx = v4344;

    // 0x180eac2d6: add rcx, qword ptr [rbp - 0x60]
    rcx = v5570;

    // 0x180eac2e1: add rcx, qword ptr [rbp - 0xd0]
    rcx = t84;

    // 0x180eac2e8: add rcx, qword ptr [rbp - 0xc0]
    rcx = t85;

    // 0x180eac2ef: add rcx, rdx
    rcx = t86;

    // 0x180eac2f2: mov rdx, rcx
    rdx = v6399;

    // 0x180eac2ff: add rcx, rdx
    rcx = t87;

    // 0x180eac306: add rcx, rax
    rcx = v6411;

    // 0x180eac309: mov rdx, rcx
    rdx = v6423;

    // 0x180eac310: mov rcx, qword ptr [rbp - 0x160]
    rcx = v3862;

    // 0x180eac317: sub rdi, rcx
    rdi = t88;

    // 0x180eac31c: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v5181;

    // 0x180eac330: or r15, qword ptr [rbp - 0xb0]
    r15 = v2920;

    // 0x180eac337: mov r10, qword ptr [rbp - 0x30]
    r10 = v5890;

    // 0x180eac33b: or r15, r10
    r15 = v6486;

    // 0x180eac342: sub r14, rcx
    r14 = t89;

    // 0x180eac345: lea rax, [r15 + rcx]
    rax = v6444;

    // 0x180eac349: sub r14, r15
    r14 = v6499;

    // 0x180eac34c: sub rdi, r15
    rdi = v6446;

    // 0x180eac34f: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6149;

    // 0x180eac353: imul r14, rcx
    r14 = v6509;

    // 0x180eac357: add rax, r14
    rax = t90;

    // 0x180eac35a: sub rdi, r14
    rdi = t91;

    // 0x180eac361: add rdi, rax
    rdi = v6531;

    // 0x180eac364: mov r8, qword ptr [rbp - 0x88]
    r8 = v5318;

    // 0x180eac372: mov r11, qword ptr [rbp - 0x58]
    r11 = v2901;

    // 0x180eac37e: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v5641;

    // 0x180eac385: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v5598;

    // 0x180eac38c: sub rdx, rsi
    rdx = t92;

    // 0x180eac395: or rax, rbx
    rax = v6263;

    // 0x180eac39c: add rdx, rsi
    rdx = v6596;

    // 0x180eac3a3: mov rdx, qword ptr [rbp - 0x110]
    rdx = v4841;

    // 0x180eac3aa: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v5611;

    // 0x180eac3b1: sub rdi, rdx
    rdi = t93;

    // 0x180eac3b8: add rdi, rdx
    rdi = v6647;

    // 0x180eac3c2: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v5628;

    // 0x180eac3c9: sub rdx, r12
    rdx = v6682;

    // 0x180eac3d0: add rdx, r12
    rdx = v5826;

    // 0x180eac3da: mov rdx, qword ptr [rbp - 0x150]
    rdx = v4570;

    // 0x180eac3e1: or rdx, qword ptr [rbp - 0x190]
    rdx = v6715;

    // 0x180eac3e8: mov rax, rbx
    rax = v6263;

    // 0x180eac3eb: mov r15, rbx
    r15 = v6263;

    // 0x180eac3f5: or rax, rcx
    rax = v6525;

    // 0x180eac3f8: mov rcx, rdx
    rcx = v6717;

    // 0x180eac3fb: mov r14, rdx
    r14 = v6717;

    // 0x180eac3fe: mov r12, qword ptr [rbp - 0x148]
    r12 = v4699;

    // 0x180eac405: or rcx, r12
    rcx = t94;

    // 0x180eac408: mov rbx, qword ptr [rbp - 0x158]
    rbx = v4467;

    // 0x180eac40f: or rcx, rbx
    rcx = t95;

    // 0x180eac412: mov r9, qword ptr [rbp - 0x90]
    r9 = v5322;

    // 0x180eac419: or rcx, r9
    rcx = t96;

    // 0x180eac41c: or rcx, r10
    rcx = v6770;

    // 0x180eac41f: or rcx, rax
    rcx = t97;

    // 0x180eac42c: imul rdx, rcx
    rdx = t98;

    // 0x180eac43a: add rcx, rdx
    rcx = t99;

    // 0x180eac43d: imul rcx, rsi
    rcx = t100;

    // 0x180eac448: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4374;

    // 0x180eac44f: mov rdi, qword ptr [rbp - 0x188]
    rdi = v3155;

    // 0x180eac456: imul rdx, rdi
    rdx = v6824;

    // 0x180eac464: imul rcx, rdx
    rcx = t101;

    // 0x180eac468: add rcx, rdi
    rcx = t102;

    // 0x180eac475: imul rsi, rdi
    rsi = t103;

    // 0x180eac483: imul rdi, rdx
    rdi = t104;

    // 0x180eac487: add rsi, rdi
    rsi = t105;

    // 0x180eac48a: imul rsi, qword ptr [rbp - 0xb8]
    rsi = t106;

    // 0x180eac492: add rcx, rsi
    rcx = t107;

    // 0x180eac495: sub rdi, rsi
    rdi = t108;

    // 0x180eac498: mov rdx, r9
    rdx = v6768;

    // 0x180eac49b: mov r13, r9
    r13 = v6768;

    // 0x180eac49e: or rdx, r10
    rdx = v6884;

    // 0x180eac4a4: imul rdi, rdx
    rdi = v6876;

    // 0x180eac4a8: add rdi, rcx
    rdi = t109;

    // 0x180eac4b2: mov rcx, r12
    rcx = v6750;

    // 0x180eac4b5: or rcx, rbx
    rcx = t110;

    // 0x180eac4b8: or rcx, r14
    rcx = t111;

    // 0x180eac4c9: mov r9, qword ptr [rbp - 0x180]
    r9 = v3190;

    // 0x180eac4d4: or rcx, r13
    rcx = t112;

    // 0x180eac4db: mov rbx, rcx
    rbx = v6958;

    // 0x180eac4ec: add rcx, rsi
    rcx = v6947;

    // 0x180eac4f7: add rsi, qword ptr [rbp - 0x198]
    rsi = v3059;

    // 0x180eac506: add rsi, rbx
    rsi = v6984;

    // 0x180eac509: add r9, rbx
    r9 = v6992;

    // 0x180eac510: add rcx, rsi
    rcx = v7016;

    // 0x180eac513: sub r9, rsi
    r9 = v7008;

    // 0x180eac51a: add r9, rcx
    r9 = v7020;

    // 0x180eac51d: mov rax, qword ptr [rbp - 0x98]
    rax = v3105;

    // 0x180eac527: or rax, qword ptr [rbp - 0xb0]
    rax = v7050;

    // 0x180eac52e: mov rcx, qword ptr [rbp - 0x118]
    rcx = v5502;

    // 0x180eac535: or rcx, rax
    rcx = v7064;

    // 0x180eac538: mov rax, qword ptr [rbp - 0x130]
    rax = v5410;

    // 0x180eac549: or rax, r15
    rax = v7082;

    // 0x180eac556: imul rcx, rax
    rcx = v7096;

    // 0x180eac564: mul rdx
    rax = v7102;

    // 0x180eac567: add rdx, rcx
    rdx = v7098;

    // 0x180eac58b: mov rdx, qword ptr [rbp - 0x120]
    rdx = v5667;

    // 0x180eac596: mov rsi, qword ptr [rbp - 0x128]
    rsi = v5654;

    // 0x180eac5a4: add rdx, rsi
    rdx = v7156;

    // 0x180eac5a7: add rdx, rcx
    rdx = v7150;

    // 0x180eac5cf: mov rdx, qword ptr [rbp - 0x170]
    rdx = v2839;

    // 0x180eac5d6: add r8, rdx
    r8 = t113;

    // 0x180eac5d9: add r8, rax
    r8 = t114;

    // 0x180eac607: sub cl, r8b
    rcx = t115;

    // 0x180eac61f: add r9, qword ptr [rbp - 0x168]
    r9 = t116;

    // 0x180eac644: add r10, rdx
    r10 = t117;

    // 0x180eac651: mov rcx, r11
    rcx = v6583;

    // 0x180eac657: add r10, rax
    r10 = t118;

    // 0x180eac65a: add sil, r8b
    rsi = t119;

    // 0x180eac669: sub al, sil
    rax = t120;

    // 0x180eac66c: mul cl
    rax = t121;

    // 0x180eac66e: mov ebx, r9d
    rbx = t122;

    // 0x180eac671: sub bl, sil
    rbx = t123;

    // 0x180eac674: sub bl, al
    rbx = t124;

    // 0x180eac676: mov edi, r10d
    rdi = t125;

    // 0x180eac679: sub dil, sil
    rdi = t126;

    // 0x180eac67c: add esi, eax
    rsi = t127;

    // 0x180eac67e: sub dil, al
    rdi = t128;

    // 0x180eac681: mov edx, dword ptr [rbp - 0x64]
    rdx = t129;

    // 0x180eac684: mov ecx, dword ptr [rbp - 0x68]
    rcx = t66;

    // 0x180eac687: and cl, dl
    rcx = t130;

    // 0x180eac689: mov eax, ebx
    rax = t131;

    // 0x180eac68b: mul cl
    rax = t132;

    // 0x180eac68d: add sil, al
    rsi = t133;

    // 0x180eac690: sub dil, al
    rdi = t134;

    // 0x180eac693: mov eax, edi
    rax = t135;

    // 0x180eac695: mul r12b
    rax = t136;

    // 0x180eac698: mov ebx, eax
    rbx = t137;

    // 0x180eac69a: add bl, sil
    rbx = t138;

    // 0x180eac6ae: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3367;

    // 0x180eac6be: shr r8, 8
    r8 = t139;

    // 0x180eac6cc: sub rax, r8
    rax = t140;

    // 0x180eac6d3: add rax, r8
    rax = v7579;

    // 0x180eac6d6: and dl, r11b
    rdx = t141;

    // 0x180eac6d9: and dl, byte ptr [rbp - 5]
    rdx = t142;

    // 0x180eac6dc: movzx esi, dl
    rsi = t143;

    // 0x180eac6df: mov rdi, qword ptr [rbp - 0x178]
    rdi = v4480;

    // 0x180eac6e6: and edi, esi
    rdi = t144;

    // 0x180eac6f2: sub rsi, rax
    rsi = t145;

    // 0x180eac6f5: mov r15, qword ptr [rbp - 0xa8]
    r15 = v4374;

    // 0x180eac6fc: imul rsi, r15
    rsi = v7638;

    // 0x180eac700: shr r9, 8
    r9 = t146;

    // 0x180eac704: sub r9, rax
    r9 = t147;

    // 0x180eac707: sub r9, rsi
    r9 = t148;

    // 0x180eac70a: imul r9, rdi
    r9 = t149;

    // 0x180eac70e: shr r10, 8
    r10 = t150;

    // 0x180eac712: sub r10, rax
    r10 = t151;

    // 0x180eac715: add rax, rsi
    rax = t152;

    // 0x180eac718: sub r10, rsi
    r10 = t153;

    // 0x180eac71b: add rax, r9
    rax = t154;

    // 0x180eac71e: sub r10, r9
    r10 = t155;

    // 0x180eac721: mov r14, qword ptr [rbp - 0x90]
    r14 = v5322;

    // 0x180eac728: imul r10, r14
    r10 = v7718;

    // 0x180eac72c: add r10, rax
    r10 = t156;

    // 0x180eac739: sub rsi, r10
    rsi = t157;

    // 0x180eac73c: mov r12, qword ptr [rbp - 0x30]
    r12 = v5890;

    // 0x180eac744: add rsi, r10
    rsi = v7732;

    // 0x180eac747: mov al, 0xb9
    rax = t158;

    // 0x180eac749: sub al, bl
    rax = t159;

    // 0x180eac74b: mul cl
    rax = t160;

    // 0x180eac74f: add al, bl
    rax = t161;

    // 0x180eac751: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5318;

    // 0x180eac75e: mov rax, rsi
    rax = v7756;

    // 0x180eac761: shr rax, 0x30
    rax = t162;

    // 0x180eac771: shr rsi, 0x20
    rsi = t163;

    // 0x180eac77c: mov rax, qword ptr [rbp - 0x58]
    rax = v2901;

    // 0x180eac782: mov bl, 0xda
    rbx = t164;

    // 0x180eac784: sub bl, al
    rbx = t165;

    // 0x180eac786: mov rdi, rax
    rdi = v7828;

    // 0x180eac7a0: mov r11, qword ptr [rbp - 0x60]
    r11 = v5570;

    // 0x180eac7a4: mov rax, qword ptr [rbp - 0xa0]
    rax = v5585;

    // 0x180eac7e2: add r8, rdi
    r8 = v7927;

    // 0x180eac7f2: imul r9, r15
    r9 = v7959;

    // 0x180eac800: imul rsi, r14
    rsi = v7986;

    // 0x180eac81f: add r8, r10
    r8 = v7998;

    // 0x180eac843: mov rax, r8
    rax = v8030;

    // 0x180eac8a1: mov r8, r11
    r8 = v7887;

    // 0x180eac8a4: mov r9, r15
    r9 = v7646;

    // 0x180eac8a7: imul rax, r15
    rax = v8195;

    // 0x180eac8bb: mov r11, r12
    r11 = v7750;

    // 0x180eac8be: add rsi, rax
    rsi = v8211;

    // 0x180eac8d9: mov r12, rcx
    r12 = v7788;

    // 0x180eac8e2: mov rax, rsi
    rax = v8242;

    // 0x180eac924: mov rax, rdx
    rax = v8344;

    // 0x180eac931: mov rax, rdx
    rax = v8344;

    // 0x180eac95b: mov r8, qword ptr [rbp - 0x1a0]
    r8 = v4252;

    // 0x180eac97e: add rax, r8
    rax = v8452;

    // 0x180eac981: imul rax, r9
    rax = v8454;

    // 0x180eac995: imul rcx, qword ptr [rbp - 0xb8]
    rcx = t166;

    // 0x180eac99d: sub r8, rcx
    r8 = t167;

    // 0x180eac9aa: add rdx, r8
    rdx = t168;

    // 0x180eac9ad: imul rdx, r14
    rdx = v8498;

    // 0x180eac9b1: sub r8, rdx
    r8 = t169;

    // 0x180eac9be: add rsi, r8
    rsi = t170;

    // 0x180eac9c5: sub r8, rsi
    r8 = v8510;

    // 0x180eac9d2: add rdi, r8
    rdi = t171;

    // 0x180eac9d5: imul rdi, qword ptr [rbp - 0x38]
    rdi = v8542;

    // 0x180eac9da: sub r8, rdi
    r8 = t172;

    // 0x180eac9dd: mov r9, r8
    r9 = v8554;

    // 0x180eac9ea: add r8, r9
    r8 = t173;

    // 0x180eac9f5: mov r9, r10
    r9 = v8442;

    // 0x180eac9f8: add r9, qword ptr [rbp - 0xa0]
    r9 = v5585;

    // 0x180eaca02: add r9, rcx
    r9 = t174;

    // 0x180eaca05: add r9, rdx
    r9 = t175;

    // 0x180eaca08: add r9, rsi
    r9 = v8604;

    // 0x180eaca0b: add r9, rdi
    r9 = t176;

    // 0x180eaca0e: add r9, r8
    r9 = v8620;

    // 0x180eaca1b: add rax, r9
    rax = t177;

    // 0x180eaca1e: add rax, qword ptr [rbp - 0x28]
    rax = t178;

    // 0x180eaca29: pop rbp
    rbp = v2057;

    // 0x180398d9d: mov rsp, r12
    rsp = v8304;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6551;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6628;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6663;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6696;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6807;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v6906;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7040;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180206f9d: pop rbx
    rbx = v8714;

    // 0x180206f9e: pop rdi
    rdi = v8680;

    // 0x180206f9f: pop rsi
    rsi = v8722;

    // 0x180206fa0: pop r12
    r12 = v8716;

    // 0x180206fa2: pop r14
    r14 = v8706;

    // 0x180206fa4: pop r15
    r15 = v8702;

    // 0x180390143: pop rax
    rax = v8734;

    // 0x18039025e: pop rbx
    rbx = v8876;

    // 0x18039025f: pop rax
    rax = v8959;

    // 0x1803901b4: pop rax
    rax = v9086;

    // 0x181266d05: mov rax, qword ptr [r12]
    rax = v9513;

    // 0x1813055ae: mov rbp, qword ptr [r12 + 0x170]
    rbp = v9247;

    // 0x1813055c0: mov rsi, rbp
    rsi = v9665;

    // 0x1813055c3: xor rsi, rax
    rsi = v9667;

    // 0x1813055ca: mov rcx, rsi
    rcx = v9678;

    // 0x1813055d1: mov rdx, rsi
    rdx = v9678;

    // 0x1813055e3: mov r11, qword ptr [r12 + 0x1a0]
    r11 = v9578;

    // 0x1813055eb: mov r14, qword ptr [r12 + 0x1b0]
    r14 = v9606;

    // 0x181305604: mov rsi, rbp
    rsi = v9665;

    // 0x181305607: xor rsi, rax
    rsi = v9733;

    // 0x18130560e: mov rcx, rsi
    rcx = v9744;

    // 0x181305615: mov rdi, rsi
    rdi = v9744;

    // 0x181305629: mov r8, rdi
    r8 = v9784;

    // 0x181305645: mov rdi, rbp
    rdi = v9665;

    // 0x181305648: xor rdi, rsi
    rdi = v9806;

    // 0x18130564f: mov rcx, rdi
    rcx = v9817;

    // 0x181305656: mov r9, rdi
    r9 = v9817;

    // 0x181305690: mov rdi, rbp
    rdi = v9665;

    // 0x181305693: xor rdi, rsi
    rdi = v9900;

    // 0x18130569a: mov rcx, rdi
    rcx = v9911;

    // 0x1813056a1: mov r9, rdi
    r9 = v9911;

    // 0x1813056db: mov rdi, rbp
    rdi = v9665;

    // 0x1813056de: xor rdi, rsi
    rdi = v9981;

    // 0x1813056e5: mov rcx, rdi
    rcx = v9992;

    // 0x1813056ec: mov r9, rdi
    r9 = v9992;

    // 0x181305760: mov rdi, r11
    rdi = v9718;

    // 0x18130576a: mov rcx, rdi
    rcx = v10149;

    // 0x181305771: mov rdx, rdi
    rdx = v10149;

    // 0x181305788: mov r10, r11
    r10 = v9718;

    // 0x18130578b: mov rbx, r11
    rbx = v9718;

    // 0x181305795: mov rcx, r10
    rcx = v10198;

    // 0x18130579c: mov r11, r10
    r11 = v10198;

    // 0x1813057d2: sub rsi, r12
    rsi = v10278;

    // 0x181305800: mov r10, rbx
    r10 = v10189;

    // 0x18130580a: mov rcx, r10
    rcx = v10338;

    // 0x181305811: mov r11, r10
    r11 = v10338;

    // 0x181305856: mov r11, rbx
    r11 = v10189;

    // 0x181305859: mov r15, rbx
    r15 = v10189;

    // 0x18130586b: mov rcx, r11
    rcx = v10453;

    // 0x181305872: mov rbx, r11
    rbx = v10453;

    // 0x1813058a9: mov r11, r15
    r11 = v10433;

    // 0x1813058b3: mov rcx, r11
    rcx = v10537;

    // 0x1813058ba: mov rbx, r11
    rbx = v10537;

    // 0x1813058cc: mov r15, rcx
    r15 = v10575;

    // 0x1813058e9: add rsi, r12
    rsi = v10085;

    // 0x1813058ec: mov rdi, rbx
    rdi = v10606;

    // 0x1813058ef: sub rdi, rsi
    rdi = v10632;

    // 0x1813058fc: mov r11, rbp
    r11 = v9665;

    // 0x1813058ff: xor r11, r10
    r11 = v10642;

    // 0x181305906: mov rcx, r11
    rcx = v10653;

    // 0x18130590d: mov rax, r11
    rax = v10653;

    // 0x181305935: mov r10, rbp
    r10 = v9665;

    // 0x181305938: xor r10, rdi
    r10 = v10703;

    // 0x18130593f: mov rcx, r10
    rcx = v10714;

    // 0x181305946: mov r11, r10
    r11 = v10714;

    // 0x181305981: mov r10, rbp
    r10 = v9665;

    // 0x181305984: xor r10, rdi
    r10 = v10793;

    // 0x18130598b: mov rcx, r10
    rcx = v10804;

    // 0x181305992: mov r11, r10
    r11 = v10804;

    // 0x1813059ce: mov r11, rbp
    r11 = v9665;

    // 0x1813059d9: xor r11, r10
    r11 = v10888;

    // 0x1813059e0: mov rcx, r11
    rcx = v10910;

    // 0x1813059e7: mov rbx, r11
    rbx = v10910;

    // 0x181305a19: mov rbx, rcx
    rbx = v10980;

    // 0x181305a26: xor rbp, r10
    rbp = v10989;

    // 0x181305a2d: mov rcx, rbp
    rcx = v10998;

    // 0x181305a34: mov r15, rbp
    r15 = v10998;

    // 0x181305a5a: add r9, rsi
    r9 = v10624;

    // 0x181305a5d: mov rax, r15
    rax = v11056;

    // 0x181305a60: sub rax, r9
    rax = v11082;

    // 0x181305a74: mov rbx, rcx
    rbx = v11102;

    // 0x181305aa7: mov r8, qword ptr [rsp + 0xb8]
    r8 = v9509;

    // 0x181305aaf: mov rax, qword ptr [r8 + 0x1a8]
    rax = v9591;

    // 0x181305ac0: mov r10, rax
    r10 = v11172;

    // 0x181305ac3: mov r11, rax
    r11 = v11172;

    // 0x181305acd: mov rcx, r10
    rcx = v11187;

    // 0x181305ad4: mov rax, r10
    rax = v11187;

    // 0x181305aef: mov r10, r11
    r10 = v11178;

    // 0x181305af2: mov r15, r11
    r15 = v11178;

    // 0x181305afc: mov rcx, r10
    rcx = v11240;

    // 0x181305b03: mov r11, r10
    r11 = v11240;

    // 0x181305b34: sub rdx, rdi
    rdx = v11311;

    // 0x181305b7c: mov r11, r15
    r11 = v11231;

    // 0x181305b86: mov rcx, r11
    rcx = v11402;

    // 0x181305b8d: mov r14, r11
    r14 = v11402;

    // 0x181305bd3: mov r11, r15
    r11 = v11231;

    // 0x181305bd6: mov r12, r15
    r12 = v11231;

    // 0x181305be8: mov rcx, r11
    rcx = v11521;

    // 0x181305bef: mov r14, r11
    r14 = v11521;

    // 0x181305c38: mov r15, rcx
    r15 = v11620;

    // 0x181305c45: mov r14, r12
    r14 = v11501;

    // 0x181305c4f: mov rcx, r14
    rcx = v11640;

    // 0x181305c56: mov r13, r14
    r13 = v11640;

    // 0x181305c63: mov rbp, r15
    rbp = v11669;

    // 0x181305c78: mov rax, r13
    rax = v11689;

    // 0x181305c7b: sub rax, r9
    rax = v11707;

    // 0x181305c7e: sub rax, rbx
    rax = v11709;

    // 0x181305c81: sub rax, rdx
    rax = v11717;

    // 0x181305c84: mov rbx, rdx
    rbx = v11334;

    // 0x181305c94: mov r10, qword ptr [r8 + 0x10]
    r10 = v8945;

    // 0x181305ca2: mov r11, r10
    r11 = v11745;

    // 0x181305cac: mov rcx, r11
    rcx = v11758;

    // 0x181305cb3: mov rax, r11
    rax = v11758;

    // 0x181305cca: mov rdx, r8
    rdx = v11170;

    // 0x181305ccd: mov r12, r10
    r12 = v11745;

    // 0x181305cd7: mov rcx, r12
    rcx = v11807;

    // 0x181305cde: mov r11, r12
    r11 = v11807;

    // 0x181305d1a: mov r14, r10
    r14 = v11745;

    // 0x181305d24: mov rcx, r14
    rcx = v11889;

    // 0x181305d2b: mov r15, r14
    r15 = v11889;

    // 0x181305d5f: mov r14, r10
    r14 = v11745;

    // 0x181305d69: mov rcx, r14
    rcx = v11963;

    // 0x181305d70: mov r15, r14
    r15 = v11963;

    // 0x181305dab: mov rcx, r10
    rcx = v12035;

    // 0x181305db2: mov rax, r10
    rax = v12035;

    // 0x181305dc6: mov r13, qword ptr [rdx]
    r13 = v9546;

    // 0x181305dc9: mov r14, rdx
    r14 = v11796;

    // 0x181305de4: sub rax, r9
    rax = v12075;

    // 0x181305de7: sub rax, qword ptr [rsp + 0x60]
    rax = v12115;

    // 0x181305dec: sub rax, rbx
    rax = v12123;

    // 0x181305def: sub rax, rsi
    rax = v12131;

    // 0x181305dff: add rdi, r13
    rdi = v12082;

    // 0x181305e0a: add rdi, rbx
    rdi = v12157;

    // 0x181305e0d: add rdi, rsi
    rdi = v12176;

    // 0x181305e2f: add rdx, rcx
    rdx = v12194;

    // 0x181305e32: mov rsi, rdx
    rsi = v12229;

    // 0x181305e3d: mov rax, qword ptr [rsp + 0x80]
    rax = v11369;

    // 0x181305e4a: mov r8, qword ptr [rsp + 0x68]
    r8 = v11473;

    // 0x181305e52: mov rax, qword ptr [rsp + 0x40]
    rax = v11125;

    // 0x181305e57: or rax, rdi
    rax = v12268;

    // 0x181305e5a: mov rbx, rdi
    rbx = v12218;

    // 0x181305e65: mov r11, rax
    r11 = v12270;

    // 0x181305e72: imul rax, r8
    rax = v12299;

    // 0x181305e83: mov r10, r14
    r10 = v12084;

    // 0x181305e86: mov rax, qword ptr [r14 + 0x38]
    rax = v8686;

    // 0x181305e8a: mov r14, qword ptr [r14 + 0x50]
    r14 = v9070;

    // 0x181305e93: mov rdx, qword ptr [r10 + 0x78]
    rdx = v8694;

    // 0x181305e97: mov rdi, qword ptr [r10 + 0x178]
    rdi = v8736;

    // 0x181305e9e: mov r15, qword ptr [r10 + 0x198]
    r15 = v9565;

    // 0x181305ea8: imul rcx, qword ptr [r10 + 8]
    rcx = v8879;

    // 0x181305eb1: mov r12, r10
    r12 = v12315;

    // 0x181305eb4: mov rsi, qword ptr [rsp + 0x28]
    rsi = v9720;

    // 0x181305ec3: mov r9, qword ptr [rsp + 0x78]
    r9 = v10106;

    // 0x181305ec8: or r9, rcx
    r9 = v12381;

    // 0x181305ed3: or rcx, rbp
    rcx = v11676;

    // 0x181305ed6: or rcx, r11
    rcx = v12297;

    // 0x181305ede: sub rax, r15
    rax = t179;

    // 0x181305ee1: imul rcx, rax
    rcx = v12426;

    // 0x181305ee5: add rcx, r15
    rcx = t180;

    // 0x181305ef9: add rax, rdi
    rax = t181;

    // 0x181305efc: sub rdx, rax
    rdx = t182;

    // 0x181305f09: add rcx, rdx
    rcx = t183;

    // 0x181305f0c: or r9, qword ptr [rsp + 0xc0]
    r9 = v12383;

    // 0x181305f14: or r9, qword ptr [rsp + 0xc8]
    r9 = v12492;

    // 0x181305f1c: or r9, rbx
    r9 = v12499;

    // 0x181305f3c: add rdx, rbx
    rdx = v12519;

    // 0x181305f3f: mov r10, qword ptr [rsp + 0x98]
    r10 = v10260;

    // 0x181305f53: sub rbx, rdx
    rbx = v12515;

    // 0x181305f65: add r11, rbx
    r11 = v12565;

    // 0x181305f68: mov rdx, qword ptr [rsp + 0x90]
    rdx = v10575;

    // 0x181305f79: or rdx, rbp
    rdx = v11676;

    // 0x181305f7c: or rdx, r9
    rdx = v12506;

    // 0x181305f7f: imul rdx, rcx
    rdx = v12484;

    // 0x181305f8d: add rcx, rax
    rcx = t184;

    // 0x181305f90: add rcx, rdx
    rcx = t185;

    // 0x181305fa2: imul rax, r8
    rax = v12639;

    // 0x181306013: add r9, rdi
    r9 = t186;

    // 0x181306016: add r9, rdx
    r9 = t187;

    // 0x181306023: add rdx, rdi
    rdx = t188;

    // 0x181306033: add rdx, rdi
    rdx = t189;

    // 0x181306048: mov ebp, r9d
    rbp = t190;

    // 0x18130604b: shr ebp, 8
    rbp = t191;

    // 0x18130604e: sub ebp, edi
    rbp = t191;

    // 0x181306050: add ebp, r14d
    rbp = t192;

    // 0x1813060a2: mov r8, qword ptr [rsp + 0x40]
    r8 = v12336;

    // 0x1813060bb: mov r10d, edx
    r10 = t193;

    // 0x1813060be: shr r10d, 8
    r10 = t194;

    // 0x1813060c2: sub r10d, ebp
    r10 = t194;

    // 0x1813060c5: sub r10d, ebx
    r10 = t194;

    // 0x1813060c8: sub r10d, r11d
    r10 = t194;

    // 0x1813060cb: add r10d, r14d
    r10 = t195;

    // 0x1813060ff: mov rax, qword ptr [rsp + 0x28]
    rax = v9720;

    // 0x18130618b: mov eax, r9d
    rax = t196;

    // 0x18130618e: sub al, sil
    rax = t197;

    // 0x181306191: add al, 0xd0
    rax = t198;

    // 0x181306193: mul cl
    rax = t199;

    // 0x181306195: mov ebx, eax
    rbx = t200;

    // 0x181306197: add bl, sil
    rbx = t201;

    // 0x1813061bc: mov rsi, qword ptr [rsp + 0x40]
    rsi = v12336;

    // 0x1813061df: mov eax, edx
    rax = t202;

    // 0x1813061e1: sub al, bl
    rax = t203;

    // 0x1813061e3: sub al, dil
    rax = t203;

    // 0x1813061e6: sub al, r8b
    rax = t203;

    // 0x1813061e9: add al, 0xd0
    rax = t204;

    // 0x1813061eb: mul r14b
    rax = t205;

    // 0x1813061ee: mov r10d, eax
    r10 = t206;

    // 0x181306200: add bl, dil
    rbx = t201;

    // 0x181306203: add bl, r8b
    rbx = t201;

    // 0x181306206: add bl, al
    rbx = t201;

    // 0x181306208: mov al, 0xb
    rax = t207;

    // 0x18130620a: sub al, bl
    rax = t207;

    // 0x18130620c: mul r15b
    rax = t205;

    // 0x18130620f: mov edi, eax
    rdi = t208;

    // 0x181306211: mov al, byte ptr [rsp + 6]
    rax = t209;

    // 0x181306215: and al, byte ptr [rsp + 7]
    rax = t209;

    // 0x18130622f: add bl, dil
    rbx = t201;

    // 0x181306232: add bl, al
    rbx = t201;

    // 0x181306234: add bl, 0x30
    rbx = t210;

    // 0x181306237: mov r12, qword ptr [rsp + 0xb8]
    r12 = v9509;

    // 0x18130628d: shr r9, 0x20
    r9 = t211;

    // 0x181306291: sub r9d, r13d
    r9 = t212;

    // 0x181306294: add r9d, eax
    r9 = t213;

    // 0x181306297: mov r10, qword ptr [rsp + 0x98]
    r10 = v10260;

    // 0x1813062c2: mov rcx, qword ptr [rsp + 0x40]
    rcx = v12336;

    // 0x1813062d7: shr rdx, 0x20
    rdx = t214;

    // 0x1813062db: sub edx, r9d
    rdx = t215;

    // 0x1813062de: sub edx, esi
    rdx = t215;

    // 0x1813062e0: sub edx, edi
    rdx = t215;

    // 0x1813062e2: add edx, eax
    rdx = t216;

    // 0x181306329: mov rsi, qword ptr [rsp + 0x90]
    rsi = v12701;

    // 0x181306359: mov r13, qword ptr [rsp + 0x100]
    r13 = v10189;

    // 0x181306475: mov rdi, r13
    rdi = v13994;

    // 0x1813064a6: mov r11, qword ptr [rsp + 0xb0]
    r11 = v11676;

    // 0x1813064b6: mov r13, qword ptr [rsp + 0x60]
    r13 = v12218;

    // 0x1813064f5: mov r14, qword ptr [rsp + 0xd0]
    r14 = v12082;

    // 0x181306536: mov r10, qword ptr [rsp + 0xe8]
    r10 = v11231;

    // 0x1813065bc: mov rax, rcx
    rax = v14632;

    // 0x1813065ca: mov rdi, rdx
    rdi = v14658;

    // 0x1813065da: mov r8, r10
    r8 = v14680;

    // 0x1813065f4: mov r10, r11
    r10 = v14530;

    // 0x18130660b: mov rdi, rsi
    rdi = v14839;

    // 0x181306652: mov r11, qword ptr [rsp + 0xd8]
    r11 = v12096;

    // 0x1813066b8: mov rax, r11
    rax = v15086;

    // 0x1813066c1: mov r8, r13
    r8 = v14552;

    // 0x1813066e5: mov rdi, qword ptr [rsp + 0x78]
    rdi = v12546;

    // 0x1813066ea: mov r11, qword ptr [rsp + 0x68]
    r11 = v12577;

    // 0x1813066ef: sub rdi, r11
    rdi = v15286;

    // 0x1813066fc: add rcx, rdi
    rcx = v15298;

    // 0x181306708: sub rdi, rcx
    rdi = v15290;

    // 0x181306715: add rdx, rdi
    rdx = v15320;

    // 0x181306721: sub rdi, rdx
    rdi = v15312;

    // 0x18130672e: add rsi, rdi
    rsi = v15342;

    // 0x181306735: sub rdi, rsi
    rdi = v15334;

    // 0x181306738: mov r9, rdi
    r9 = v15356;

    // 0x181306745: add rdi, r9
    rdi = v15366;

    // 0x18130674c: add rax, qword ptr [rsp + 0x70]
    rax = v12319;

    // 0x181306751: add rax, qword ptr [rsp + 0x80]
    rax = v15380;

    // 0x181306759: add rax, r11
    rax = v15388;

    // 0x18130675c: add rax, rcx
    rax = v15396;

    // 0x18130675f: add rax, rdx
    rax = v15404;

    // 0x181306762: add rax, rsi
    rax = v15412;

    // 0x181306765: add rax, rdi
    rax = v15420;

    // 0x181306784: pop rbp
    rbp = v8736;

    // 0x180d4016c: mov rbp, rsp
    rbp = v15467;

    // 0x180d40176: mov r9, qword ptr [r12 + 0xb8]
    r9 = v8888;

    // 0x180d4017e: mov rax, qword ptr [r12 + 0xc0]
    rax = v9234;

    // 0x180d40186: mov rdi, qword ptr [r12 + 0x178]
    rdi = v8736;

    // 0x180d401c3: mov rcx, rdi
    rcx = v15493;

    // 0x180d401c6: sub rcx, rsi
    rcx = t217;

    // 0x180d401c9: add rdx, rcx
    rdx = t218;

    // 0x180d401d6: add rdi, rdx
    rdi = t219;

    // 0x180d40222: mov rdx, r9
    rdx = v15489;

    // 0x180d40225: shr rdx, 0x29
    rdx = t220;

    // 0x180d4022e: mov edi, edx
    rdi = t221;

    // 0x180d40230: or edi, esi
    rdi = t222;

    // 0x180d40232: sub edx, edi
    rdx = t223;

    // 0x180d40234: add edx, esi
    rdx = t224;

    // 0x180d40236: shl rdx, 0x29
    rdx = t225;

    // 0x180d40244: and rsi, r9
    rsi = t226;

    // 0x180d40247: or rsi, rdx
    rsi = t227;

    // 0x180d4025b: add rdx, rcx
    rdx = t228;

    // 0x180d40268: add r11, rdx
    r11 = t229;

    // 0x180d40299: add rdx, rcx
    rdx = t230;

    // 0x180d402ae: mov rdi, rax
    rdi = v15809;

    // 0x180d402b8: mov rcx, rdi
    rcx = v15822;

    // 0x180d402bf: mov r13, rdi
    r13 = v15822;

    // 0x180d402d3: add rcx, rdx
    rcx = t231;

    // 0x180d402d6: mov r15, rcx
    r15 = v15853;

    // 0x180d402ea: mov rdi, rax
    rdi = v15809;

    // 0x180d402f4: mov rcx, rdi
    rcx = v15885;

    // 0x180d402fb: mov rsi, rdi
    rsi = v15885;

    // 0x180d40312: mov r9, rax
    r9 = v15809;

    // 0x180d4031c: mov rcx, r9
    rcx = v15932;

    // 0x180d40323: mov rdi, r9
    rdi = v15932;

    // 0x180d40345: mov r8, rax
    r8 = v15809;

    // 0x180d4034f: mov rcx, r8
    rcx = v15994;

    // 0x180d40356: mov r9, r8
    r9 = v15994;

    // 0x180d40384: mov rdx, qword ptr [rbp - 0x10]
    rdx = v15558;

    // 0x180d40388: imul rdx, rbx
    rdx = v16059;

    // 0x180d40390: mov rdx, qword ptr [r12 + 0x80]
    rdx = v8696;

    // 0x180d403ad: add rdx, qword ptr [r12 + 8]
    rdx = t232;

    // 0x180d403c0: imul r14, rbx
    r14 = v15634;

    // 0x180d403cb: imul r11, rbx
    r11 = v15746;

    // 0x180d403d3: imul r10, rbx
    r10 = v15784;

    // 0x180d403db: imul r15, rbx
    r15 = v15861;

    // 0x180d4040f: mov r8, rax
    r8 = v15809;

    // 0x180d40419: mov rcx, r8
    rcx = v16247;

    // 0x180d40420: mov r9, r8
    r9 = v16247;

    // 0x180d4045a: mov r8, rax
    r8 = v15809;

    // 0x180d40464: mov rcx, r8
    rcx = v16333;

    // 0x180d4046b: mov rdi, r8
    rdi = v16333;

    // 0x180d40486: mov r9, rax
    r9 = v15809;

    // 0x180d40490: mov rcx, r9
    rcx = v16384;

    // 0x180d40497: mov rsi, r9
    rsi = v16384;

    // 0x180d404dd: mov r10, r9
    r10 = v16492;

    // 0x180d404ee: mov r8, rax
    r8 = v15809;

    // 0x180d404f8: mov rcx, r8
    rcx = v16518;

    // 0x180d404ff: mov r9, r8
    r9 = v16518;

    // 0x180d40540: mov r8, rax
    r8 = v15809;

    // 0x180d4054a: mov rcx, r8
    rcx = v16612;

    // 0x180d40551: mov r9, r8
    r9 = v16612;

    // 0x180d405a1: mov rcx, rax
    rcx = v16723;

    // 0x180d405a8: mov r8, rax
    r8 = v16723;

    // 0x180d405c3: mov rax, r8
    rax = v16763;

    // 0x180d405c6: sub rax, rdx
    rax = v16781;

    // 0x180d405f3: mov r11, qword ptr [rbp - 0x18]
    r11 = v15506;

    // 0x180d40600: add rsi, rdx
    rsi = v16444;

    // 0x180d40603: mov rbx, rsi
    rbx = v16848;

    // 0x180d4062e: mov rdi, rax
    rdi = v16880;

    // 0x180d40638: mov rcx, rdi
    rcx = v16898;

    // 0x180d4063f: mov rdx, rdi
    rdx = v16898;

    // 0x180d40656: mov r9, rax
    r9 = v16880;

    // 0x180d40660: mov rcx, r9
    rcx = v16945;

    // 0x180d40667: mov r10, r9
    r10 = v16945;

    // 0x180d40686: sub rsi, rbx
    rsi = v16989;

    // 0x180d40689: mov r14, rbx
    r14 = v16856;

    // 0x180d406a0: imul rsi, rcx
    rsi = v16991;

    // 0x180d406a4: mov r15, rsi
    r15 = v17032;

    // 0x180d406c7: mov rdi, rax
    rdi = v16880;

    // 0x180d406d1: mov rcx, rdi
    rcx = v17072;

    // 0x180d406d8: mov r9, rdi
    r9 = v17072;

    // 0x180d4070b: mov rdi, rax
    rdi = v16880;

    // 0x180d40715: mov rcx, rdi
    rcx = v17146;

    // 0x180d4071c: mov r9, rdi
    r9 = v17146;

    // 0x180d40752: mov rsi, rax
    rsi = v16880;

    // 0x180d4075c: mov rcx, rsi
    rcx = v17229;

    // 0x180d40763: mov rdi, rsi
    rdi = v17229;

    // 0x180d4077a: mov r11, rax
    r11 = v16880;

    // 0x180d40784: mov rcx, r11
    rcx = v17276;

    // 0x180d4078b: mov rsi, r11
    rsi = v17276;

    // 0x180d407c4: mov r9, rax
    r9 = v16880;

    // 0x180d407ce: mov rcx, r9
    rcx = v17361;

    // 0x180d407d5: mov r10, r9
    r10 = v17361;

    // 0x180d4080d: mov rcx, rax
    rcx = v17433;

    // 0x180d40814: mov r9, rax
    r9 = v17433;

    // 0x180d40840: mov rax, qword ptr [r12 + 0x170]
    rax = v12655;

    // 0x180d40852: mov rdi, rax
    rdi = v17503;

    // 0x180d40855: mov r9, rax
    r9 = v17503;

    // 0x180d40858: xor rdi, rsi
    rdi = v17505;

    // 0x180d4085f: mov rcx, rdi
    rcx = v17518;

    // 0x180d40866: mov rax, rdi
    rax = v17518;

    // 0x180d4086d: shr rax, cl
    rax = v17533;

    // 0x180d40881: mov rdi, r9
    rdi = v17509;

    // 0x180d40884: mov r10, r9
    r10 = v17509;

    // 0x180d40887: xor rdi, rsi
    rdi = v17558;

    // 0x180d4088e: mov rcx, rdi
    rcx = v17571;

    // 0x180d40895: mov r9, rdi
    r9 = v17571;

    // 0x180d4089c: shr r9, cl
    r9 = v17586;

    // 0x180d408bc: lea r11, [r14 + r15]
    r11 = v17036;

    // 0x180d408c0: mov r14, r15
    r14 = v17036;

    // 0x180d408f0: mov r9, rdx
    r9 = v17705;

    // 0x180d40901: mov rbx, r10
    rbx = v17562;

    // 0x180d40904: mov rsi, r10
    rsi = v17562;

    // 0x180d40907: xor rsi, rdx
    rsi = v17720;

    // 0x180d4090e: mov rcx, rsi
    rcx = v17733;

    // 0x180d40915: mov rdi, rsi
    rdi = v17733;

    // 0x180d4091f: mov rcx, qword ptr [r12]
    rcx = v12237;

    // 0x180d4092a: mov rcx, qword ptr [r12 + 0x38]
    rcx = v12438;

    // 0x180d40936: mov rcx, qword ptr [r12 + 0x50]
    rcx = v9070;

    // 0x180d40949: mov rcx, qword ptr [r12 + 0x78]
    rcx = v12620;

    // 0x180d40952: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v8708;

    // 0x180d4095e: mov rcx, qword ptr [r12 + 0x120]
    rcx = v8882;

    // 0x180d4096d: mov rcx, qword ptr [r12 + 0x190]
    rcx = v8740;

    // 0x180d40983: mov rcx, qword ptr [rbp - 0x10]
    rcx = v16061;

    // 0x180d40987: mov r12, qword ptr [rbp - 0x60]
    r12 = v15588;

    // 0x180d409b8: mov rsi, rbx
    rsi = v17722;

    // 0x180d409c2: xor rsi, rdx
    rsi = v17915;

    // 0x180d409c9: mov rcx, rsi
    rcx = v17937;

    // 0x180d409d0: mov rdi, rsi
    rdi = v17937;

    // 0x180d409da: mov rcx, qword ptr [rbp - 0x30]
    rcx = v15709;

    // 0x180d409de: mov r12, qword ptr [rbp - 0xb8]
    r12 = v16125;

    // 0x180d40a1f: mov rdi, rbx
    rdi = v17722;

    // 0x180d40a22: xor rdi, rsi
    rdi = v18043;

    // 0x180d40a29: mov rcx, rdi
    rcx = v18054;

    // 0x180d40a30: mov r8, rdi
    r8 = v18054;

    // 0x180d40a4b: mov rax, r8
    rax = v18094;

    // 0x180d40a4e: mov r12, qword ptr [rbp - 0x138]
    r12 = v16856;

    // 0x180d40a55: sub rax, r12
    rax = v18112;

    // 0x180d40a5f: sub rax, r15
    rax = v18124;

    // 0x180d40a85: add rax, r11
    rax = v17652;

    // 0x180d40a95: mov rax, qword ptr [rbp - 0x28]
    rax = v16140;

    // 0x180d40aae: mov r13, r9
    r13 = v18220;

    // 0x180d40ab1: xor r13, r8
    r13 = v18222;

    // 0x180d40ab8: mov rcx, r13
    rcx = v18233;

    // 0x180d40abf: mov rdx, r13
    rdx = v18233;

    // 0x180d40ad3: mov rax, r9
    rax = v18220;

    // 0x180d40ad6: xor rax, rdi
    rax = v18262;

    // 0x180d40add: mov rcx, rax
    rcx = v18273;

    // 0x180d40ae4: mov rsi, rax
    rsi = v18273;

    // 0x180d40b16: mov rdx, r9
    rdx = v18220;

    // 0x180d40b19: xor rdx, rax
    rdx = v18340;

    // 0x180d40b20: mov rcx, rdx
    rcx = v18351;

    // 0x180d40b27: mov r8, rdx
    r8 = v18351;

    // 0x180d40b2e: shr r8, cl
    r8 = v18366;

    // 0x180d40b48: mov rcx, qword ptr [rbp - 0x18]
    rcx = v15506;

    // 0x180d40b4c: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v15525;

    // 0x180d40b5c: imul r10, rcx
    r10 = v18208;

    // 0x180d40b72: mov rdi, r9
    rdi = v18220;

    // 0x180d40b75: xor rdi, rax
    rdi = v18451;

    // 0x180d40b7c: mov rcx, rdi
    rcx = v18462;

    // 0x180d40b83: mov r8, rdi
    r8 = v18462;

    // 0x180d40ba6: mov rax, qword ptr [rbp - 0x48]
    rax = v16155;

    // 0x180d40baa: mov rdx, r15
    rdx = v18218;

    // 0x180d40bb1: mov rax, r9
    rax = v18220;

    // 0x180d40bbe: mov r9, rcx
    r9 = v18554;

    // 0x180d40bcb: mov r15, qword ptr [rbp - 0x40]
    r15 = v17812;

    // 0x180d40bcf: mov rdi, r15
    rdi = v18560;

    // 0x180d40bd2: imul rdi, r13
    rdi = t233;

    // 0x180d40bd6: mov rcx, qword ptr [rbp - 0x58]
    rcx = v16170;

    // 0x180d40bda: add rdi, qword ptr [rcx + rdx]
    rdi = v18564;

    // 0x180d40be8: xor rax, rdx
    rax = v18578;

    // 0x180d40bef: mov rcx, rax
    rcx = v18587;

    // 0x180d40bf6: mov r8, rax
    r8 = v18587;

    // 0x180d40bfd: shr r8, cl
    r8 = v18602;

    // 0x180d40c03: mov rbx, r9
    rbx = v18556;

    // 0x180d40c12: sub r8, r12
    r8 = v18638;

    // 0x180d40c1c: sub r8, qword ptr [rbp - 0x78]
    r8 = v18653;

    // 0x180d40c20: sub r8, r14
    r8 = v18661;

    // 0x180d40c3a: add r11, qword ptr [rbp - 0x38]
    r11 = v18695;

    // 0x180d40c56: add rcx, rax
    rcx = v18721;

    // 0x180d40c5d: mov rax, qword ptr [rbp - 0x118]
    rax = v16690;

    // 0x180d40c6b: mov rdx, qword ptr [rbp - 0x120]
    rdx = v16582;

    // 0x180d40c8a: mov r8, qword ptr [rbp - 0x88]
    r8 = v17775;

    // 0x180d40c91: imul rcx, r8
    rcx = t234;

    // 0x180d40c95: mov rsi, qword ptr [rbp - 0x50]
    rsi = v17634;

    // 0x180d40c99: or rsi, qword ptr [rbp - 0x30]
    rsi = v18163;

    // 0x180d40ca1: or rsi, qword ptr [rbp - 0xe0]
    rsi = v17014;

    // 0x180d40cb2: mov r12, rsi
    r12 = v18840;

    // 0x180d40cb5: imul r12, r8
    r12 = v18796;

    // 0x180d40cc7: imul r9, r12
    r9 = t235;

    // 0x180d40ccb: add r9, rcx
    r9 = t236;

    // 0x180d40cce: imul r8, rdx
    r8 = t237;

    // 0x180d40cd2: imul r12, rax
    r12 = t238;

    // 0x180d40cd6: mov r11, qword ptr [rbp - 0xf8]
    r11 = v17838;

    // 0x180d40cdd: add r8, r11
    r8 = t239;

    // 0x180d40ce0: add r12, r8
    r12 = t240;

    // 0x180d40ce3: mov rax, rbx
    rax = v18620;

    // 0x180d40ce6: or rax, qword ptr [rbp - 0x28]
    rax = v18418;

    // 0x180d40cea: imul r12, rax
    r12 = v18887;

    // 0x180d40cee: mov rdx, rax
    rdx = v18897;

    // 0x180d40cf1: add r12, r9
    r12 = t241;

    // 0x180d40d02: imul rcx, r15
    rcx = t242;

    // 0x180d40d06: imul r15, rsi
    r15 = v18560;

    // 0x180d40d0d: imul r13, r15
    r13 = t243;

    // 0x180d40d11: add r13, rcx
    r13 = t244;

    // 0x180d40d14: imul r15, rax
    r15 = t245;

    // 0x180d40d18: add r15, rdi
    r15 = t246;

    // 0x180d40d1b: imul r15, rdx
    r15 = v18953;

    // 0x180d40d1f: add r15, r13
    r15 = t247;

    // 0x180d40d34: mov r13, qword ptr [rbp - 0x90]
    r13 = v16076;

    // 0x180d40d3f: imul r13, rsi
    r13 = v18988;

    // 0x180d40d5b: add r13, qword ptr [rbp - 0x98]
    r13 = t248;

    // 0x180d40d62: imul r13, rdx
    r13 = v19023;

    // 0x180d40d66: mov r14, rdx
    r14 = v18908;

    // 0x180d40d69: add r13, rdi
    r13 = t249;

    // 0x180d40d7a: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v15489;

    // 0x180d40d81: imul rdi, rbx
    rdi = t250;

    // 0x180d40d85: mov r8, rsi
    r8 = v18840;

    // 0x180d40d88: imul r8, rbx
    r8 = v19049;

    // 0x180d40d9a: imul r10, r8
    r10 = t251;

    // 0x180d40d9e: imul r9, rbx
    r9 = t252;

    // 0x180d40da2: mov rdx, qword ptr [rbp - 0x18]
    rdx = v15506;

    // 0x180d40dae: shr rbx, cl
    rbx = t253;

    // 0x180d40db1: add r10, rdi
    r10 = t254;

    // 0x180d40db4: imul r8, rax
    r8 = t255;

    // 0x180d40db8: add r9, rbx
    r9 = t256;

    // 0x180d40dbb: add r8, r9
    r8 = t257;

    // 0x180d40dc5: imul r8, r14
    r8 = v19119;

    // 0x180d40dc9: add r8, r10
    r8 = t258;

    // 0x180d40dda: mov r10, qword ptr [rbp - 0x80]
    r10 = v17825;

    // 0x180d40df8: add r9, rcx
    r9 = v19156;

    // 0x180d40dff: add r10, rbx
    r10 = v19092;

    // 0x180d40e06: add rsi, r10
    rsi = v19184;

    // 0x180d40e09: imul rsi, r14
    rsi = v19196;

    // 0x180d40e0d: add rsi, r9
    rsi = v19204;

    // 0x180d40e1e: imul ecx, r11d
    rcx = t259;

    // 0x180d40e22: mov r15, r11
    r15 = v18877;

    // 0x180d40e2a: mov r9d, ecx
    r9 = t259;

    // 0x180d40e2d: and r9d, edi
    r9 = t260;

    // 0x180d40e30: mov rdx, qword ptr [rbp - 0x100]
    rdx = v16867;

    // 0x180d40e37: lea r11d, [rcx + rdx]
    r11 = t261;

    // 0x180d40e3b: and r11d, edi
    r11 = t262;

    // 0x180d40e45: mov eax, ecx
    rax = t259;

    // 0x180d40e47: shr eax, 0xf
    rax = t263;

    // 0x180d40e4a: mov r14d, eax
    r14 = t263;

    // 0x180d40e4d: and r14d, edi
    r14 = t264;

    // 0x180d40e56: seta bl
    rbx = t265;

    // 0x180d40e59: add r10d, ebx
    r10 = t266;

    // 0x180d40e5c: add eax, r10d
    rax = t267;

    // 0x180d40e5f: and edi, eax
    rdi = t268;

    // 0x180d40e61: shl eax, 0xf
    rax = t269;

    // 0x180d40e64: or eax, r11d
    rax = t270;

    // 0x180d40e6e: shr ecx, 0x1e
    rcx = t271;

    // 0x180d40e71: add cl, r9b
    rcx = t272;

    // 0x180d40e78: seta dil
    rdi = t273;

    // 0x180d40e83: sete r9b
    r9 = t274;

    // 0x180d40e87: and bl, r9b
    rbx = t275;

    // 0x180d40e8a: or bl, dil
    rbx = t276;

    // 0x180d40e8d: add bl, cl
    rbx = t277;

    // 0x180d40e8f: movzx ecx, bl
    rcx = t278;

    // 0x180d40e92: shl ecx, 0x1e
    rcx = t279;

    // 0x180d40e95: and eax, 0x3fffffff
    rax = t280;

    // 0x180d40e9a: or eax, ecx
    rax = t281;

    // 0x180d40ea6: mov r9, rax
    r9 = v19440;

    // 0x180d40ea9: xor r9, rdi
    r9 = t282;

    // 0x180d40eac: imul r9, rdi
    r9 = t283;

    // 0x180d40eb0: mov rcx, r9
    rcx = v19458;

    // 0x180d40eb3: shr rcx, 0x3c
    rcx = t284;

    // 0x180d40eb7: mov r11, r9
    r11 = v19458;

    // 0x180d40eba: shr r11, 0x20
    r11 = t285;

    // 0x180d40ebe: shr r11, cl
    r11 = t286;

    // 0x180d40ec1: xor r11, r9
    r11 = t287;

    // 0x180d40ec4: imul r11, rdi
    r11 = t288;

    // 0x180d40ed2: mov r10, rax
    r10 = v19440;

    // 0x180d40ed5: xor r10, r9
    r10 = t289;

    // 0x180d40ed8: imul r10, r9
    r10 = t290;

    // 0x180d40edc: mov rcx, r10
    rcx = v19509;

    // 0x180d40edf: shr rcx, 0x3c
    rcx = t291;

    // 0x180d40ee3: mov rdi, r10
    rdi = v19509;

    // 0x180d40ee6: shr rdi, 0x20
    rdi = t292;

    // 0x180d40eea: shr rdi, cl
    rdi = t293;

    // 0x180d40eed: xor rdi, r10
    rdi = t294;

    // 0x180d40ef0: imul rdi, r9
    rdi = t295;

    // 0x180d40ef4: xor r11, rdi
    r11 = t296;

    // 0x180d40f01: xor r10, r11
    r10 = t297;

    // 0x180d40f0e: mov r11, rax
    r11 = v19440;

    // 0x180d40f11: xor r11, r9
    r11 = t298;

    // 0x180d40f14: imul r11, r9
    r11 = t299;

    // 0x180d40f18: mov rcx, r11
    rcx = v19576;

    // 0x180d40f1b: shr rcx, 0x3c
    rcx = t300;

    // 0x180d40f1f: mov rbx, r11
    rbx = v19576;

    // 0x180d40f22: shr rbx, 0x20
    rbx = t301;

    // 0x180d40f26: shr rbx, cl
    rbx = t302;

    // 0x180d40f29: xor rbx, r11
    rbx = t303;

    // 0x180d40f2c: imul rbx, r9
    rbx = t304;

    // 0x180d40f30: xor rbx, rdi
    rbx = t305;

    // 0x180d40f3d: xor r11, rbx
    r11 = t306;

    // 0x180d40f4a: xor rax, r9
    rax = t307;

    // 0x180d40f4d: imul rax, r9
    rax = t308;

    // 0x180d40f51: mov rcx, rax
    rcx = v19641;

    // 0x180d40f54: shr rcx, 0x3c
    rcx = t309;

    // 0x180d40f58: mov rbx, rax
    rbx = v19641;

    // 0x180d40f5b: shr rbx, 0x20
    rbx = t310;

    // 0x180d40f5f: shr rbx, cl
    rbx = t311;

    // 0x180d40f62: or r11, r10
    r11 = t312;

    // 0x180d40f65: xor rbx, rax
    rbx = t313;

    // 0x180d40f68: imul rbx, r9
    rbx = t314;

    // 0x180d40f6c: xor rbx, rdi
    rbx = t315;

    // 0x180d40f79: xor rax, rbx
    rax = t316;

    // 0x180d40f7c: or rax, r11
    rax = t317;

    // 0x180d40f7f: mov rax, qword ptr [rbp - 0xd8]
    rax = v13598;

    // 0x180d40f86: mov rcx, qword ptr [rbp - 0x58]
    rcx = v18744;

    // 0x180d40f91: mov rcx, qword ptr [rbp - 0x40]
    rcx = v18965;

    // 0x180d40fb3: sete cl
    rcx = t318;

    // 0x180d40fb6: and r15, 0xffffffffffffff00
    r15 = t319;

    // 0x180d40fbd: or rcx, r15
    rcx = t320;

    // 0x180d40fce: mov rax, qword ptr [rbp - 0x158]
    rax = v16426;

    // 0x180d40fd5: mov rcx, rax
    rcx = v19814;

    // 0x180d40ff8: mov r12, rax
    r12 = v19814;

    // 0x180d41005: add rax, rcx
    rax = v19849;

    // 0x180d41017: sub rcx, rax
    rcx = v19843;

    // 0x180d41024: add rsi, rcx
    rsi = v19882;

    // 0x180d41027: mov rax, qword ptr [rbp - 0xe0]
    rax = v17014;

    // 0x180d4102e: imul rsi, rax
    rsi = v19884;

    // 0x180d41048: sub rcx, rdx
    rcx = v19909;

    // 0x180d41061: sub rcx, rdx
    rcx = v19940;

    // 0x180d41075: mov r11, qword ptr [rbp - 0x28]
    r11 = v18418;

    // 0x180d41079: imul rdx, r11
    rdx = v19994;

    // 0x180d41081: or r11, rax
    r11 = v20002;

    // 0x180d41084: or r11, qword ptr [rbp - 0x38]
    r11 = v20019;

    // 0x180d41092: mov rdi, qword ptr [rbp - 0x18]
    rdi = v15506;

    // 0x180d410a3: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v15493;

    // 0x180d410aa: add r15, rsi
    r15 = t321;

    // 0x180d410ad: add r15, rax
    r15 = t322;

    // 0x180d410bd: sub cl, r15b
    rcx = t323;

    // 0x180d410f1: add rcx, rsi
    rcx = t324;

    // 0x180d410f4: add rcx, rax
    rcx = t325;

    // 0x180d41103: add dl, r15b
    rdx = t326;

    // 0x180d41113: sub al, dl
    rax = t327;

    // 0x180d41119: add sil, dl
    rsi = t326;

    // 0x180d4111c: mov ebx, ecx
    rbx = t328;

    // 0x180d4111e: sub bl, sil
    rbx = t329;

    // 0x180d41121: mov eax, ebx
    rax = t330;

    // 0x180d41123: mul r10b
    rax = t331;

    // 0x180d41126: lea edx, [rsi + rax]
    rdx = t332;

    // 0x180d4112c: neg sil
    rsi = t333;

    // 0x180d4112f: sub sil, al
    rsi = t334;

    // 0x180d41132: sub bl, al
    rbx = t335;

    // 0x180d41134: mov r14b, byte ptr [rbp - 3]
    r14 = t336;

    // 0x180d41138: and r14b, byte ptr [rbp - 2]
    r14 = t336;

    // 0x180d4113c: and r14b, byte ptr [rbp - 4]
    r14 = t336;

    // 0x180d41140: mov dl, byte ptr [rbp - 6]
    rdx = t337;

    // 0x180d41143: mov r13d, edx
    r13 = t338;

    // 0x180d4114a: and r13b, dil
    r13 = t339;

    // 0x180d4114d: mov al, byte ptr [rbp - 1]
    rax = t340;

    // 0x180d41150: and r13b, al
    r13 = t339;

    // 0x180d41159: or r13b, r14b
    r13 = t339;

    // 0x180d41162: and r13b, al
    r13 = t339;

    // 0x180d4117d: add sil, 0xc2
    rsi = t341;

    // 0x180d41181: mov eax, esi
    rax = t342;

    // 0x180d41183: mul r13b
    rax = t343;

    // 0x180d41197: sub bl, al
    rbx = t335;

    // 0x180d41199: mov eax, ebx
    rax = t344;

    // 0x180d4119b: mul dil
    rax = t345;

    // 0x180d4119e: mov ebx, eax
    rbx = t346;

    // 0x180d411a2: mov rax, qword ptr [rbp - 0x108]
    rax = v17788;

    // 0x180d411a9: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v17762;

    // 0x180d411d2: shr r15, 8
    r15 = t347;

    // 0x180d411e0: sub rdx, r15
    rdx = t348;

    // 0x180d411e3: mov rax, r12
    rax = v19847;

    // 0x180d41202: mov r9, r12
    r9 = v20526;

    // 0x180d4120c: or rax, qword ptr [rbp - 0x110]
    rax = v16803;

    // 0x180d41213: mov rdi, r11
    rdi = v20026;

    // 0x180d41216: or rdi, rax
    rdi = v20549;

    // 0x180d41219: mov r8, qword ptr [rbp - 0x48]
    r8 = v18620;

    // 0x180d4121d: or rdi, r8
    rdi = v20551;

    // 0x180d41220: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v17838;

    // 0x180d41227: mov r10, qword ptr [rbp - 0x40]
    r10 = v19794;

    // 0x180d4122b: sub rsi, r10
    rsi = t349;

    // 0x180d4122e: imul rsi, rdi
    rsi = v20571;

    // 0x180d41232: add rsi, r10
    rsi = t350;

    // 0x180d41235: mov r10, qword ptr [rbp - 0xd8]
    r10 = v13598;

    // 0x180d41243: or rax, qword ptr [rbp - 0xa0]
    rax = v18822;

    // 0x180d4124a: mov rdi, qword ptr [rbp - 0x100]
    rdi = v16867;

    // 0x180d41251: mov rsi, qword ptr [rbp - 0x148]
    rsi = v17722;

    // 0x180d4125b: imul rax, rsi
    rax = v20615;

    // 0x180d4125f: mov rsi, qword ptr [rbp - 0x140]
    rsi = v18220;

    // 0x180d41277: add rsi, rdi
    rsi = v20637;

    // 0x180d41288: or r11, r8
    r11 = v20676;

    // 0x180d41295: imul rax, r11
    rax = v20690;

    // 0x180d412b5: mov eax, dword ptr [rbp - 0x38]
    rax = t332;

    // 0x180d412b8: add al, byte ptr [rbp - 1]
    rax = t351;

    // 0x180d412bb: add bl, al
    rbx = t352;

    // 0x180d412bd: add rdx, r15
    rdx = v20477;

    // 0x180d412c4: mov rsi, qword ptr [rbp - 0x70]
    rsi = v16492;

    // 0x180d412d8: sub rax, rdx
    rax = t353;

    // 0x180d412df: add rax, rdx
    rax = v20739;

    // 0x180d412e2: shr rcx, 8
    rcx = t354;

    // 0x180d412e6: sub rcx, rax
    rcx = t355;

    // 0x180d412e9: mov rdx, rcx
    rdx = v20798;

    // 0x180d412ec: mov r15, qword ptr [rbp - 0xe0]
    r15 = v17014;

    // 0x180d412f3: imul rdx, r15
    rdx = v20806;

    // 0x180d412f7: lea rsi, [rax + rdx]
    rsi = t356;

    // 0x180d412fb: neg rax
    rax = t357;

    // 0x180d412fe: sub rax, rdx
    rax = t358;

    // 0x180d4130b: add rax, rdi
    rax = t359;

    // 0x180d41319: mov r8, qword ptr [rbp - 0x68]
    r8 = v17705;

    // 0x180d41324: sub rcx, rdx
    rcx = t360;

    // 0x180d4132c: add rsi, rax
    rsi = v20814;

    // 0x180d4132f: sub rcx, rax
    rcx = v20873;

    // 0x180d41336: add rcx, rsi
    rcx = v20885;

    // 0x180d41340: mov rax, rcx
    rax = v20905;

    // 0x180d41343: shr rax, 0x30
    rax = t361;

    // 0x180d41355: shr rcx, 0x20
    rcx = t362;

    // 0x180d41361: mov al, 0xaf
    rax = t363;

    // 0x180d41363: sub al, r14b
    rax = t364;

    // 0x180d4136d: mul r11b
    rax = t365;

    // 0x180d41370: mov esi, eax
    rsi = t366;

    // 0x180d41372: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v20432;

    // 0x180d413b5: lea r10d, [rsi + r14]
    r10 = t367;

    // 0x180d413bc: add r10b, al
    r10 = t368;

    // 0x180d413c1: sub al, r10b
    rax = t369;

    // 0x180d413d4: add r10b, dl
    r10 = t368;

    // 0x180d413d7: add al, r10b
    rax = t370;

    // 0x180d413da: add r9, qword ptr [rbp - 0xc8]
    r9 = v20508;

    // 0x180d413ee: mov rdi, qword ptr [rbp - 0x70]
    rdi = v20751;

    // 0x180d413fd: sub r8, rdx
    r8 = v21138;

    // 0x180d41400: imul r8, r15
    r8 = v21146;

    // 0x180d4140b: lea rsi, [rdx + r9]
    rsi = v21107;

    // 0x180d4140f: sub rcx, rdx
    rcx = v21165;

    // 0x180d4141b: mov r9, qword ptr [rbp - 0x18]
    r9 = v20326;

    // 0x180d41423: add rsi, r12
    rsi = v21183;

    // 0x180d41426: sub rcx, r12
    rcx = v21191;

    // 0x180d4142e: add rcx, rsi
    rcx = v21213;

    // 0x180d41431: mov r12, qword ptr [rbp - 0xd8]
    r12 = v13598;

    // 0x180d41440: mov rax, rcx
    rax = v21233;

    // 0x180d41464: mov rax, qword ptr [rbp - 0x120]
    rax = v16582;

    // 0x180d41471: mov rcx, qword ptr [rbp - 0x118]
    rcx = v16690;

    // 0x180d4148d: mov rax, qword ptr [rbp - 0x168]
    rax = v16185;

    // 0x180d41494: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v17762;

    // 0x180d414ab: mov rdx, rax
    rdx = v21326;

    // 0x180d414cc: mov rdi, rsi
    rdi = v21324;

    // 0x180d414cf: mov rsi, rdx
    rsi = v21362;

    // 0x180d414d5: sub rsi, rax
    rsi = v21374;

    // 0x180d414dc: add rax, rcx
    rax = v21336;

    // 0x180d414df: add rsi, rax
    rsi = v21394;

    // 0x180d414e2: mov rax, rsi
    rax = v21402;

    // 0x180d4152f: mov eax, r13d
    rax = t371;

    // 0x180d41532: mul dl
    rax = t372;

    // 0x180d41534: add al, cl
    rax = t373;

    // 0x180d4153e: mov rax, rsi
    rax = v21452;

    // 0x180d4154d: mov rax, rsi
    rax = v21452;

    // 0x180d41569: mov rdx, qword ptr [rbp - 0x78]
    rdx = v20004;

    // 0x180d4156d: mov rcx, qword ptr [rbp - 0x80]
    rcx = v19973;

    // 0x180d41586: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v19818;

    // 0x180d4158d: add rcx, qword ptr [rbp - 0x108]
    rcx = v17788;

    // 0x180d41594: add rcx, qword ptr [rbp - 0x98]
    rcx = v21600;

    // 0x180d415a2: add rcx, qword ptr [rbp - 0x50]
    rcx = v21616;

    // 0x180d415a6: add rcx, qword ptr [rbp - 0x30]
    rcx = v21624;

    // 0x180d415ad: add rcx, rax
    rcx = v21640;

    // 0x180d415c8: pop rbp
    rbp = v15462;

    // 0x1803e37e8: mov rsp, r12
    rsp = v21241;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v12349;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v18910;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v19737;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v19037;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v8698;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v8891;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v19142;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v19208;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v9083;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v8885;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v20583;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v8726;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v20657;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v8736;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v20706;

    // 0x180206fb8: mov r12, r9
    r12 = v21728;

    // 0x180206fbb: mov r14, r8
    r14 = v21706;

    // 0x180206fbe: mov rsi, rcx
    rsi = v21714;

    // 0x180206fc1: mov r9, qword ptr [rsp + 0xa0]
    r9 = v18220;

    // 0x180206fd3: mov rbx, r9
    rbx = v21888;

    // 0x180206fda: mov r8, rbx
    r8 = v21894;

    // 0x180206fe1: mov rcx, rbx
    rcx = v21894;

    // 0x180206feb: mov r13, rdx
    r13 = v21716;

    // 0x180206fee: mov rbp, qword ptr [rsp + 0xa8]
    rbp = v17966;

    // 0x180207164: shl r12, 0x31
    r12 = t374;

    // 0x180207168: or rbp, r12
    rbp = t375;

    // 0x18020716e: shl r14, 6
    r14 = t376;

    // 0x180207172: add r14, rbp
    r14 = t377;

    // 0x180207179: shl r13, 6
    r13 = t378;

    // 0x18020717d: add r13, rbp
    r13 = t379;

    // 0x180207188: pop rbx
    rbx = v21734;

    // 0x180207189: pop rbp
    rbp = v21756;

    // 0x18020718a: pop rdi
    rdi = v21700;

    // 0x18020718b: pop rsi
    rsi = v21742;

    // 0x18020718c: pop r12
    r12 = v21736;

    // 0x18020718e: pop r13
    r13 = v21746;

    // 0x180207190: pop r14
    r14 = v21726;

    // 0x180207192: pop r15
    r15 = v21722;

    // 0x180390143: pop rax
    rax = v21890;

    // 0x18039025e: pop rbx
    rbx = v22022;

    // 0x18039025f: pop rax
    rax = v22111;

    // 0x1803901b4: pop rax
    rax = v22238;

    // 0x180390241: lea r12, [rsp + 8]
    r12 = 0x7fff001fee40;

    // 0x180de5291: mov rax, qword ptr [r12]
    rax = v22665;

    // 0x180eff09b: mov rbp, rsp
    rbp = v22797;

    // 0x180eff09e: sub rsp, 0x180
    rsp = 0x7fff001fecb0;

    // 0x180eff0a5: mov rdi, qword ptr [r12 + 0x178]
    rdi = v22025;

    // 0x180eff0ad: mov r10, qword ptr [r12 + 0x1a0]
    r10 = v22730;

    // 0x180eff0b5: mov r14, qword ptr [r12 + 0x1b0]
    r14 = v22758;

    // 0x180eff0d1: sub rax, rdi
    rax = t380;

    // 0x180eff0d8: sub rax, r8
    rax = t381;

    // 0x180eff0e5: add rcx, rax
    rcx = t382;

    // 0x180eff125: mov r11d, ebx
    r11 = 0x1;

    // 0x180eff145: add r8, rdi
    r8 = t383;

    // 0x180eff148: add r8, rax
    r8 = v22986;

    // 0x180eff15c: mov rsi, r10
    rsi = v22821;

    // 0x180eff166: mov rcx, rsi
    rcx = v23024;

    // 0x180eff16d: mov rdx, rsi
    rdx = v23024;

    // 0x180eff181: mov r8, r10
    r8 = v22821;

    // 0x180eff18b: mov rcx, r8
    rcx = v23064;

    // 0x180eff192: mov r9, r8
    r9 = v23064;

    // 0x180eff1b4: mov rdi, r10
    rdi = v22821;

    // 0x180eff1be: mov rcx, rdi
    rcx = v23126;

    // 0x180eff1c5: mov rax, rdi
    rax = v23126;

    // 0x180eff1e3: mov rdi, r10
    rdi = v22821;

    // 0x180eff1f4: mov rcx, rdi
    rcx = v23195;

    // 0x180eff1fb: mov r8, rdi
    r8 = v23195;

    // 0x180eff252: mov r8, r10
    r8 = v22821;

    // 0x180eff25c: mov rcx, r8
    rcx = v23315;

    // 0x180eff263: mov r10, r8
    r10 = v23315;

    // 0x180eff284: mov r15, qword ptr [r12 + 0x1a8]
    r15 = v22743;

    // 0x180eff296: mov r9, rcx
    r9 = v23378;

    // 0x180eff2aa: mov rdx, r15
    rdx = v23372;

    // 0x180eff2b4: mov rcx, rdx
    rcx = v23409;

    // 0x180eff2bb: mov rax, rdx
    rax = v23409;

    // 0x180eff2d2: mov r10, r15
    r10 = v23372;

    // 0x180eff2d8: imul r10, r8
    r10 = 0xdd0e99d68ef23345;

    // 0x180eff2dc: mov rcx, r10
    rcx = v23456;

    // 0x180eff2e3: mov rdx, r10
    rdx = v23456;

    // 0x180eff2f4: imul rdx, r8
    rdx = 0x7b0c0703749ef7f3;

    // 0x180eff2f8: imul rsi, r9
    rsi = 0x0;

    // 0x180eff31c: mov rdi, r15
    rdi = v23372;

    // 0x180eff326: mov rcx, rdi
    rcx = v23538;

    // 0x180eff32d: mov r8, rdi
    r8 = v23538;

    // 0x180eff353: mov r9, rcx
    r9 = v23602;

    // 0x180eff364: mov rdi, r15
    rdi = v23372;

    // 0x180eff36e: mov rcx, rdi
    rcx = v23628;

    // 0x180eff375: mov r8, rdi
    r8 = v23628;

    // 0x180eff389: and al, bl
    rax = 0x0;

    // 0x180eff38b: xor r8, rdx
    r8 = 0xb071531d8ae253e5;

    // 0x180eff38e: movabs rcx, 0xc9454ca5b97e9b05
    rcx = 0xc9454ca5b97e9b05;

    // 0x180eff39d: sete dil
    rdi = 0x0;

    // 0x180eff3a1: mov ebx, edi
    rbx = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t384;
    *(uint8_t*)0x7fff001fee4e = t385;
    *(uint8_t*)0x7fff001fee4d = t386;
    *(uint8_t*)0x7fff001fee4c = t387;
    *(uint8_t*)0x7fff001fee4b = t388;
    *(uint8_t*)0x7fff001fee4a = t389;
    *(uint8_t*)0x7fff001fee49 = t390;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t391;
    *(uint8_t*)0x7fff001fee7e = t392;
    *(uint8_t*)0x7fff001fee7d = t393;
    *(uint8_t*)0x7fff001fee7c = t394;
    *(uint8_t*)0x7fff001fee7b = t395;
    *(uint8_t*)0x7fff001fee7a = t396;
    *(uint8_t*)0x7fff001fee79 = t397;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t398;
    *(uint8_t*)0x7fff001fee26 = t399;
    *(uint8_t*)0x7fff001fee25 = t400;
    *(uint8_t*)0x7fff001fee24 = t401;
    *(uint8_t*)0x7fff001fee23 = t402;
    *(uint8_t*)0x7fff001fee22 = t403;
    *(uint8_t*)0x7fff001fee21 = t404;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t405;
    *(uint8_t*)0x7fff001feebe = t406;
    *(uint8_t*)0x7fff001feebd = t407;
    *(uint8_t*)0x7fff001feebc = t408;
    *(uint8_t*)0x7fff001feebb = t409;
    *(uint8_t*)0x7fff001feeba = t410;
    *(uint8_t*)0x7fff001feeb9 = t411;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t412;
    *(uint8_t*)0x7fff001feec6 = t413;
    *(uint8_t*)0x7fff001feec5 = t414;
    *(uint8_t*)0x7fff001feec4 = t415;
    *(uint8_t*)0x7fff001feec3 = t416;
    *(uint8_t*)0x7fff001feec2 = t417;
    *(uint8_t*)0x7fff001feec1 = t418;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t419;
    *(uint8_t*)0x7fff001feee6 = t420;
    *(uint8_t*)0x7fff001feee5 = t421;
    *(uint8_t*)0x7fff001feee4 = t422;
    *(uint8_t*)0x7fff001feee3 = t423;
    *(uint8_t*)0x7fff001feee2 = t424;
    *(uint8_t*)0x7fff001feee1 = t425;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t426;
    *(uint8_t*)0x7fff001feefe = t427;
    *(uint8_t*)0x7fff001feefd = t428;
    *(uint8_t*)0x7fff001feefc = t429;
    *(uint8_t*)0x7fff001feefb = t430;
    *(uint8_t*)0x7fff001feefa = t431;
    *(uint8_t*)0x7fff001feef9 = t432;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t433;
    *(uint8_t*)0x7fff001fef0e = t434;
    *(uint8_t*)0x7fff001fef0d = t435;
    *(uint8_t*)0x7fff001fef0c = t436;
    *(uint8_t*)0x7fff001fef0b = t437;
    *(uint8_t*)0x7fff001fef0a = t438;
    *(uint8_t*)0x7fff001fef09 = t439;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t440;
    *(uint8_t*)0x7fff001fef36 = t441;
    *(uint8_t*)0x7fff001fef35 = t442;
    *(uint8_t*)0x7fff001fef34 = t443;
    *(uint8_t*)0x7fff001fef33 = t444;
    *(uint8_t*)0x7fff001fef32 = t445;
    *(uint8_t*)0x7fff001fef31 = t446;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t447;
    *(uint8_t*)0x7fff001fef66 = t448;
    *(uint8_t*)0x7fff001fef65 = t449;
    *(uint8_t*)0x7fff001fef64 = t450;
    *(uint8_t*)0x7fff001fef63 = t451;
    *(uint8_t*)0x7fff001fef62 = t452;
    *(uint8_t*)0x7fff001fef61 = t453;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t454;
    *(uint8_t*)0x7fff001fef7e = t455;
    *(uint8_t*)0x7fff001fef7d = t456;
    *(uint8_t*)0x7fff001fef7c = t457;
    *(uint8_t*)0x7fff001fef7b = t458;
    *(uint8_t*)0x7fff001fef7a = t459;
    *(uint8_t*)0x7fff001fef79 = t460;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t461;
    *(uint8_t*)0x7fff001fefbe = t462;
    *(uint8_t*)0x7fff001fefbd = t463;
    *(uint8_t*)0x7fff001fefbc = t464;
    *(uint8_t*)0x7fff001fefbb = t465;
    *(uint8_t*)0x7fff001fefba = t466;
    *(uint8_t*)0x7fff001fefb9 = t467;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803dc293: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18150a0ad: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18150a0bb: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x18150a0cd: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x18150a0df: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x18150a0f4: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x180eab711: push rbp
    *(uint8_t*)0x7fff001fee37 = t461;
    *(uint8_t*)0x7fff001fee36 = t462;
    *(uint8_t*)0x7fff001fee35 = t463;
    *(uint8_t*)0x7fff001fee34 = t464;
    *(uint8_t*)0x7fff001fee33 = t465;
    *(uint8_t*)0x7fff001fee32 = t466;
    *(uint8_t*)0x7fff001fee31 = t467;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180eab744: cmp rdx, rax
    *(bytes<0>*)<sym> = t468;

    // 0x180eab747: adc esi, 0
    *(bytes<0>*)<sym> = t469;

    // 0x180eab754: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t470;
    *(uint8_t*)0x7fff001fedfe = t471;
    *(uint8_t*)0x7fff001fedfd = t472;
    *(uint8_t*)0x7fff001fedfc = t473;
    *(uint8_t*)0x7fff001fedfb = t474;
    *(uint8_t*)0x7fff001fedfa = t475;
    *(uint8_t*)0x7fff001fedf9 = t476;
    *(uint64_t*)0x7fff001fedf8 = v2881;

    // 0x180eab76c: cmp r15, rax
    *(bytes<0>*)<sym> = 0x9f3011e93f05c4f1;

    // 0x180eab772: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v2920;

    // 0x180eab785: cmp r15, rax
    *(bytes<0>*)<sym> = 0x9f3011e93f05c4f2;

    // 0x180eab79c: cmp r15, rax
    *(bytes<0>*)<sym> = 0xca3c2c2e8f82e9ca;

    // 0x180eab7b1: cmp r15, rax
    *(bytes<0>*)<sym> = 0xca3c2c2e8f82e9c9;

    // 0x180eab7b7: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3004;

    // 0x180eab7da: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t477;
    *(uint8_t*)0x7fff001fee06 = t478;
    *(uint8_t*)0x7fff001fee05 = t479;
    *(uint8_t*)0x7fff001fee04 = t480;
    *(uint8_t*)0x7fff001fee03 = t481;
    *(uint8_t*)0x7fff001fee02 = t482;
    *(uint8_t*)0x7fff001fee01 = t483;
    *(uint64_t*)0x7fff001fee00 = v3042;

    // 0x180eab7f1: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0xf2;
    *(uint8_t*)0x7fff001fec9e = 0x82;
    *(uint8_t*)0x7fff001fec9d = 0xf8;
    *(uint8_t*)0x7fff001fec9c = 0xd6;
    *(uint8_t*)0x7fff001fec9b = 0x49;
    *(uint8_t*)0x7fff001fec9a = 0x9e;
    *(uint8_t*)0x7fff001fec99 = 0x7;
    *(uint64_t*)0x7fff001fec98 = v3059;

    // 0x180eab802: cmp r15, rax
    *(bytes<0>*)<sym> = 0xc1b4bbecf088e51;

    // 0x180eab816: cmp r15, rax
    *(bytes<0>*)<sym> = 0xc1b4bbecf088e52;

    // 0x180eab858: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = t484;
    *(uint8_t*)0x7fff001fecae = t485;
    *(uint8_t*)0x7fff001fecad = t486;
    *(uint8_t*)0x7fff001fecac = t487;
    *(uint8_t*)0x7fff001fecab = t488;
    *(uint8_t*)0x7fff001fecaa = t489;
    *(uint8_t*)0x7fff001feca9 = t490;
    *(uint64_t*)0x7fff001feca8 = v3155;

    // 0x180eab8d8: mov qword ptr [rbp - 0x98], r8
    *(uint64_t*)0x7fff001fed98 = v3105;

    // 0x180eab8e3: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t491;
    *(uint8_t*)0x7fff001fedee = t492;
    *(uint8_t*)0x7fff001feded = t493;
    *(uint8_t*)0x7fff001fedec = t494;
    *(uint8_t*)0x7fff001fedeb = t495;
    *(uint8_t*)0x7fff001fedea = t496;
    *(uint8_t*)0x7fff001fede9 = t497;
    *(uint64_t*)0x7fff001fede8 = v3313;

    // 0x180eab8eb: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = t498;
    *(uint8_t*)0x7fff001fede6 = t499;
    *(uint8_t*)0x7fff001fede5 = t500;
    *(uint8_t*)0x7fff001fede4 = t501;
    *(uint8_t*)0x7fff001fede3 = t502;
    *(uint8_t*)0x7fff001fede2 = t503;
    *(uint8_t*)0x7fff001fede1 = t504;
    *(uint64_t*)0x7fff001fede0 = v3328;

    // 0x180eab8fe: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xaca544e2897d55b8;

    // 0x180eab907: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3367;

    // 0x180eab918: mov qword ptr [rbp - 0x180], r9
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3190;

    // 0x180eab94b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x4949f1ea2af379a8;

    // 0x180eab983: mov eax, ebx
    *(bytes<0>*)<sym> = t505;

    // 0x180eab994: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x3bb552f10b4fe27d;

    // 0x180eaba16: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x9664c9b28c0a1bbd;

    // 0x180eaba56: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x2972a5add34ee219;

    // 0x180eaba9a: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x8d9ad85a6bb74d2e;

    // 0x180eabaa3: mov dword ptr [rbp - 0x74], edx
    *(uint32_t*)0x7fff001fedbc = 0x0;

    // 0x180eabb01: mov dword ptr [rbp - 0x78], ecx
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x180eabb07: mov dword ptr [rbp - 0x7c], ecx
    *(uint32_t*)0x7fff001fedb4 = 0x0;

    // 0x180eabb1a: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xc5daa9a2b6368a05;

    // 0x180eabb2f: mov qword ptr [rbp - 0x160], rax
    *(uint64_t*)0x7fff001fecd0 = v3862;

    // 0x180eabb67: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xd6b07077dca431b6;

    // 0x180eabb70: mov dword ptr [rbp - 0x70], esi
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x180eabbb0: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x6076f2d6a67fa05;

    // 0x180eabbb7: mov dword ptr [rbp - 0x6c], esi
    *(uint32_t*)0x7fff001fedc4 = 0x0;

    // 0x180eabc2e: mov qword ptr [rbp - 0x1a0], r8
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v4252;

    // 0x180eabc39: mov qword ptr [rbp - 0x138], rcx
    *(uint64_t*)0x7fff001fecf8 = v4344;

    // 0x180eabc40: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v2901;

    // 0x180eabc4e: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v4374;

    // 0x180eabc63: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v4394;

    // 0x180eabc7b: mov qword ptr [rbp - 0xf8], rsi
    *(uint64_t*)0x7fff001fed38 = v4419;

    // 0x180eabc93: cmp rdx, rcx
    *(bytes<0>*)<sym> = t506;

    // 0x180eabc9a: mov qword ptr [rbp - 0x158], rdi
    *(uint64_t*)0x7fff001fecd8 = v4467;

    // 0x180eabca8: mov qword ptr [rbp - 0x178], rsi
    *(uint64_t*)0x7fff001fecb8 = v4480;

    // 0x180eabcea: cmp rdi, rcx
    *(bytes<0>*)<sym> = t507;

    // 0x180eabcf0: mov qword ptr [rbp - 0x150], rdx
    *(uint64_t*)0x7fff001fece0 = v4570;

    // 0x180eabcfa: mov byte ptr [rbp - 5], bl
    *(uint8_t*)0x7fff001fee2b = t508;
    *(uint8_t*)0x7fff001fee2b = t508;

    // 0x180eabd0a: mov qword ptr [rbp - 0x170], r14
    *(uint8_t*)0x7fff001fecc7 = t509;
    *(uint8_t*)0x7fff001fecc6 = t510;
    *(uint8_t*)0x7fff001fecc5 = t511;
    *(uint8_t*)0x7fff001fecc4 = t512;
    *(uint8_t*)0x7fff001fecc3 = t513;
    *(uint8_t*)0x7fff001fecc2 = t514;
    *(uint8_t*)0x7fff001fecc1 = t515;
    *(uint64_t*)0x7fff001fecc0 = v2839;

    // 0x180eabd30: mov edx, r8d
    *(bytes<0>*)<sym> = t516;

    // 0x180eabd4a: cmp rdi, rcx
    *(bytes<0>*)<sym> = t517;

    // 0x180eabd51: mov qword ptr [rbp - 0x148], r8
    *(uint64_t*)0x7fff001fece8 = v4699;

    // 0x180eabd5c: mov ebx, esi
    *(bytes<0>*)<sym> = t518;

    // 0x180eabd5e: mov dword ptr [rbp - 0x64], esi
    *(uint8_t*)0x7fff001fedcc = t519;
    *(uint32_t*)0x7fff001fedcc = t518;

    // 0x180eabd93: mov qword ptr [rbp - 0x168], r8
    *(uint8_t*)0x7fff001feccf = t520;
    *(uint8_t*)0x7fff001fecce = t521;
    *(uint8_t*)0x7fff001feccd = t522;
    *(uint8_t*)0x7fff001feccc = t523;
    *(uint8_t*)0x7fff001feccb = t524;
    *(uint8_t*)0x7fff001fecca = t525;
    *(uint8_t*)0x7fff001fecc9 = t526;
    *(uint64_t*)0x7fff001fecc8 = v4775;

    // 0x180eabdfd: movzx ecx, dl
    *(bytes<0>*)<sym> = t527;
    *(bytes<0>*)<sym> = t528;

    // 0x180eabe00: mov dword ptr [rbp - 0x68], ecx
    *(uint8_t*)0x7fff001fedcb = t529;
    *(uint8_t*)0x7fff001fedca = t530;
    *(uint8_t*)0x7fff001fedc9 = t531;
    *(uint32_t*)0x7fff001fedc8 = v4902;

    // 0x180eabe03: and ecx, ebx
    *(bytes<0>*)<sym> = t532;

    // 0x180eabe05: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t533;
    *(uint8_t*)0x7fff001fed7e = t534;
    *(uint8_t*)0x7fff001fed7d = t535;
    *(uint8_t*)0x7fff001fed7c = t536;
    *(uint8_t*)0x7fff001fed7b = t537;
    *(uint8_t*)0x7fff001fed7a = t538;
    *(uint8_t*)0x7fff001fed79 = t539;
    *(uint64_t*)0x7fff001fed78 = v4913;

    // 0x180eabe13: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v4933;

    // 0x180eabe2e: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t540;
    *(uint8_t*)0x7fff001fed66 = t541;
    *(uint8_t*)0x7fff001fed65 = t542;
    *(uint8_t*)0x7fff001fed64 = t543;
    *(uint8_t*)0x7fff001fed63 = t544;
    *(uint8_t*)0x7fff001fed62 = t545;
    *(uint8_t*)0x7fff001fed61 = t546;
    *(uint64_t*)0x7fff001fed60 = v4970;

    // 0x180eabe45: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v4996;

    // 0x180eabe5e: mov qword ptr [rbp - 0x110], r14
    *(uint64_t*)0x7fff001fed20 = v4841;

    // 0x180eabe97: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x21aca428b8ecb8ee;

    // 0x180eabee3: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v5181;

    // 0x180eabf62: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v5322;

    // 0x180eabf70: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t547;
    *(uint8_t*)0x7fff001fee26 = t548;
    *(uint8_t*)0x7fff001fee25 = t549;
    *(uint8_t*)0x7fff001fee24 = t550;
    *(uint8_t*)0x7fff001fee23 = t551;
    *(uint8_t*)0x7fff001fee22 = t552;
    *(uint8_t*)0x7fff001fee21 = t553;
    *(uint64_t*)0x7fff001fee20 = v5342;

    // 0x180eabf85: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t554;
    *(uint8_t*)0x7fff001fee0e = t555;
    *(uint8_t*)0x7fff001fee0d = t556;
    *(uint8_t*)0x7fff001fee0c = t557;
    *(uint8_t*)0x7fff001fee0b = t558;
    *(uint8_t*)0x7fff001fee0a = t559;
    *(uint8_t*)0x7fff001fee09 = t560;
    *(uint64_t*)0x7fff001fee08 = v5371;

    // 0x180eabf98: cmp r11, rax
    *(bytes<0>*)<sym> = 0x5307444de3240ca5;

    // 0x180eabf9e: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v5410;

    // 0x180eabfe4: cmp r9, rax
    *(bytes<0>*)<sym> = 0x6c48254d8bdbc564;

    // 0x180eabfea: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v5502;

    // 0x180eac01c: mov qword ptr [rbp - 0x88], r14
    *(uint64_t*)0x7fff001feda8 = v5318;

    // 0x180eac026: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v5570;

    // 0x180eac032: mov qword ptr [rbp - 0xa0], r11
    *(uint64_t*)0x7fff001fed90 = v5585;

    // 0x180eac03d: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = t561;
    *(uint8_t*)0x7fff001fed5e = t562;
    *(uint8_t*)0x7fff001fed5d = t563;
    *(uint8_t*)0x7fff001fed5c = t564;
    *(uint8_t*)0x7fff001fed5b = t565;
    *(uint8_t*)0x7fff001fed5a = t566;
    *(uint8_t*)0x7fff001fed59 = t567;
    *(uint64_t*)0x7fff001fed58 = v5598;

    // 0x180eac04b: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = t568;
    *(uint8_t*)0x7fff001fed56 = t569;
    *(uint8_t*)0x7fff001fed55 = t570;
    *(uint8_t*)0x7fff001fed54 = t571;
    *(uint8_t*)0x7fff001fed53 = t572;
    *(uint8_t*)0x7fff001fed52 = t573;
    *(uint8_t*)0x7fff001fed51 = t574;
    *(uint64_t*)0x7fff001fed50 = v5611;

    // 0x180eac067: mov qword ptr [rbp - 0xe8], r13
    *(uint8_t*)0x7fff001fed4f = t575;
    *(uint8_t*)0x7fff001fed4e = t576;
    *(uint8_t*)0x7fff001fed4d = t577;
    *(uint8_t*)0x7fff001fed4c = t578;
    *(uint8_t*)0x7fff001fed4b = t579;
    *(uint8_t*)0x7fff001fed4a = t580;
    *(uint8_t*)0x7fff001fed49 = t581;
    *(uint64_t*)0x7fff001fed48 = v5628;

    // 0x180eac075: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t582;
    *(uint8_t*)0x7fff001fed6e = t583;
    *(uint8_t*)0x7fff001fed6d = t584;
    *(uint8_t*)0x7fff001fed6c = t585;
    *(uint8_t*)0x7fff001fed6b = t586;
    *(uint8_t*)0x7fff001fed6a = t587;
    *(uint8_t*)0x7fff001fed69 = t588;
    *(uint64_t*)0x7fff001fed68 = v5641;

    // 0x180eac083: mov qword ptr [rbp - 0x128], r13
    *(uint64_t*)0x7fff001fed08 = v5654;

    // 0x180eac091: mov qword ptr [rbp - 0x120], r13
    *(uint64_t*)0x7fff001fed10 = v5667;

    // 0x180eac0a0: mov dword ptr [r13 + rcx], edx
    *(uint8_t*)0x7fff001fec8b = t586;
    *(uint8_t*)0x7fff001fec8a = t587;
    *(uint8_t*)0x7fff001fec89 = t588;
    *(uint8_t*)0x7fff001fec88 = t589;
    *(uint32_t*)0x7fff001fec88 = t590;

    // 0x180eac0c4: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x4d8b3efb7d706254;

    // 0x180eac0cb: mov qword ptr [rbp - 0x108], r9
    *(uint64_t*)0x7fff001fed28 = v5747;

    // 0x180eac0d9: mov dword ptr [rbp - 0x14], esi
    *(uint32_t*)0x7fff001fee1c = 0x0;

    // 0x180eac109: mov qword ptr [r12 + rcx], r11
    *(uint8_t*)0x1cf = t591;
    *(uint8_t*)0x1ce = t592;
    *(uint8_t*)0x1cd = t593;
    *(uint8_t*)0x1cc = t594;
    *(uint8_t*)0x1cb = t595;
    *(uint8_t*)0x1ca = t596;
    *(uint8_t*)0x1c9 = t597;
    *(uint64_t*)0x1c8 = v5626;

    // 0x180eac11f: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v5839;

    // 0x180eac142: mov dword ptr [rbp - 0x48], eax
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x180eac148: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v5890;

    // 0x180eac153: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t598;
    *(uint8_t*)0x7fff001fed76 = t599;
    *(uint8_t*)0x7fff001fed75 = t600;
    *(uint8_t*)0x7fff001fed74 = t601;
    *(uint8_t*)0x7fff001fed73 = t602;
    *(uint8_t*)0x7fff001fed72 = t603;
    *(uint8_t*)0x7fff001fed71 = t604;
    *(uint64_t*)0x7fff001fed70 = v5912;

    // 0x180eac226: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v6149;

    // 0x180eac270: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x64d581cf8dce1611;

    // 0x180eac30c: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t605;
    *(uint8_t*)0x7fff001fee0e = t606;
    *(uint8_t*)0x7fff001fee0d = t607;
    *(uint8_t*)0x7fff001fee0c = t608;
    *(uint8_t*)0x7fff001fee0b = t609;
    *(uint8_t*)0x7fff001fee0a = t610;
    *(uint8_t*)0x7fff001fee09 = t611;
    *(uint64_t*)0x7fff001fee08 = v6423;

    // 0x180eac36b: mov qword ptr [r8], rdx
    *(uint8_t*)0x7fff001fee47 = t612;
    *(uint8_t*)0x7fff001fee46 = t613;
    *(uint8_t*)0x7fff001fee45 = t614;
    *(uint8_t*)0x7fff001fee44 = t615;
    *(uint8_t*)0x7fff001fee43 = t616;
    *(uint8_t*)0x7fff001fee42 = t617;
    *(uint8_t*)0x7fff001fee41 = t618;
    *(uint64_t*)0x7fff001fee40 = v6431;

    // 0x180eac36e: mov qword ptr [r8 + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = t619;
    *(uint8_t*)0x7fff001fee7e = t620;
    *(uint8_t*)0x7fff001fee7d = t621;
    *(uint8_t*)0x7fff001fee7c = t622;
    *(uint8_t*)0x7fff001fee7b = t623;
    *(uint8_t*)0x7fff001fee7a = t624;
    *(uint8_t*)0x7fff001fee79 = t625;
    *(uint64_t*)0x7fff001fee78 = v6551;

    // 0x180eac39f: mov qword ptr [r8 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t626;
    *(uint8_t*)0x7fff001feebe = t627;
    *(uint8_t*)0x7fff001feebd = t628;
    *(uint8_t*)0x7fff001feebc = t629;
    *(uint8_t*)0x7fff001feebb = t630;
    *(uint8_t*)0x7fff001feeba = t631;
    *(uint8_t*)0x7fff001feeb9 = t632;
    *(uint64_t*)0x7fff001feeb8 = v6628;

    // 0x180eac3bb: mov qword ptr [r8 + 0x80], rdi
    *(uint64_t*)0x7fff001feec0 = v6663;

    // 0x180eac3d3: mov qword ptr [r8 + 0xc8], rdx
    *(uint64_t*)0x7fff001fef08 = v6696;

    // 0x180eac3ee: mov qword ptr [rbp - 0x140], rbx
    *(uint64_t*)0x7fff001fecf0 = v6263;

    // 0x180eac441: mov qword ptr [r8 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t633;
    *(uint8_t*)0x7fff001fef36 = t634;
    *(uint8_t*)0x7fff001fef35 = t635;
    *(uint8_t*)0x7fff001fef34 = t636;
    *(uint8_t*)0x7fff001fef33 = t637;
    *(uint8_t*)0x7fff001fef32 = t638;
    *(uint8_t*)0x7fff001fef31 = t639;
    *(uint64_t*)0x7fff001fef30 = v6807;

    // 0x180eac4ab: mov qword ptr [r8 + 0x138], rdi
    *(uint8_t*)0x7fff001fef7f = t640;
    *(uint8_t*)0x7fff001fef7e = t641;
    *(uint8_t*)0x7fff001fef7d = t642;
    *(uint8_t*)0x7fff001fef7c = t643;
    *(uint8_t*)0x7fff001fef7b = t644;
    *(uint8_t*)0x7fff001fef7a = t645;
    *(uint8_t*)0x7fff001fef79 = t646;
    *(uint64_t*)0x7fff001fef78 = v6906;

    // 0x180eac584: mov qword ptr [r8 + 0x170], r9
    *(uint64_t*)0x7fff001fefb0 = v7040;

    // 0x180eac5aa: mov qword ptr [r8 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v7160;

    // 0x180eac5b1: mov qword ptr [r8 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v7173;

    // 0x180eac5e8: mov dword ptr [rbp - 0x18], eax
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x180eac66e: mov ebx, r9d
    *(bytes<0>*)<sym> = t647;

    // 0x180eac676: mov edi, r10d
    *(bytes<0>*)<sym> = t648;

    // 0x180eac67c: add esi, eax
    *(bytes<0>*)<sym> = t649;

    // 0x180eac681: mov edx, dword ptr [rbp - 0x64]
    *(bytes<0>*)<sym> = t518;

    // 0x180eac689: mov eax, ebx
    *(bytes<0>*)<sym> = t650;

    // 0x180eac693: mov eax, edi
    *(bytes<0>*)<sym> = t651;

    // 0x180eac698: mov ebx, eax
    *(bytes<0>*)<sym> = t652;

    // 0x180eac6ba: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v7561;

    // 0x180eac6dc: movzx esi, dl
    *(bytes<0>*)<sym> = t653;
    *(bytes<0>*)<sym> = t654;

    // 0x180eac6e6: and edi, esi
    *(bytes<0>*)<sym> = t655;

    // 0x180eac765: mov byte ptr [rcx + 0x19f], al
    *(uint8_t*)0x7fff001fefdf = t656;
    *(uint8_t*)0x7fff001fefdf = t656;

    // 0x180eac76b: mov dword ptr [rcx + 0x199], esi
    *(uint8_t*)0x7fff001fefdc = t657;
    *(uint8_t*)0x7fff001fefdb = t658;
    *(uint8_t*)0x7fff001fefda = t659;
    *(uint8_t*)0x7fff001fefd9 = t660;
    *(uint32_t*)0x7fff001fefd9 = t661;

    // 0x180eac775: mov word ptr [rcx + 0x19d], si
    *(uint8_t*)0x7fff001fefde = t662;
    *(uint8_t*)0x7fff001fefdd = t663;
    *(uint16_t*)0x7fff001fefdd = t664;

    // 0x180206eb2: push r15
    *(uint8_t*)0x7fff001feff7 = t665;
    *(uint8_t*)0x7fff001feff6 = t666;
    *(uint8_t*)0x7fff001feff5 = t667;
    *(uint8_t*)0x7fff001feff4 = t668;
    *(uint8_t*)0x7fff001feff3 = t669;
    *(uint8_t*)0x7fff001feff2 = t670;
    *(uint8_t*)0x7fff001feff1 = t671;
    *(uint64_t*)0x7fff001feff0 = v8702;

    // 0x180206eb4: push r14
    *(uint8_t*)0x7fff001fefef = t672;
    *(uint8_t*)0x7fff001fefee = t673;
    *(uint8_t*)0x7fff001fefed = t674;
    *(uint8_t*)0x7fff001fefec = t675;
    *(uint8_t*)0x7fff001fefeb = t676;
    *(uint8_t*)0x7fff001fefea = t677;
    *(uint8_t*)0x7fff001fefe9 = t678;
    *(uint64_t*)0x7fff001fefe8 = v8706;

    // 0x180206eb6: push r12
    *(uint64_t*)0x7fff001fefe0 = v8716;

    // 0x180206eb8: push rsi
    *(uint8_t*)0x7fff001fefdf = t679;
    *(uint8_t*)0x7fff001fefde = t680;
    *(uint8_t*)0x7fff001fefdd = t681;
    *(uint8_t*)0x7fff001fefdc = t682;
    *(uint8_t*)0x7fff001fefdb = t683;
    *(uint8_t*)0x7fff001fefda = t684;
    *(uint8_t*)0x7fff001fefd9 = t685;
    *(uint64_t*)0x7fff001fefd8 = v8722;

    // 0x180206eb9: push rdi
    *(uint8_t*)0x7fff001fefd7 = t686;
    *(uint8_t*)0x7fff001fefd6 = t687;
    *(uint8_t*)0x7fff001fefd5 = t688;
    *(uint8_t*)0x7fff001fefd4 = t689;
    *(uint8_t*)0x7fff001fefd3 = t690;
    *(uint8_t*)0x7fff001fefd2 = t691;
    *(uint8_t*)0x7fff001fefd1 = t692;
    *(uint64_t*)0x7fff001fefd0 = v8680;

    // 0x180206eba: push rbx
    *(uint8_t*)0x7fff001fefcf = t693;
    *(uint8_t*)0x7fff001fefce = t694;
    *(uint8_t*)0x7fff001fefcd = t695;
    *(uint8_t*)0x7fff001fefcc = t696;
    *(uint8_t*)0x7fff001fefcb = t697;
    *(uint8_t*)0x7fff001fefca = t698;
    *(uint8_t*)0x7fff001fefc9 = t699;
    *(uint64_t*)0x7fff001fefc8 = v8714;

    // 0x180206ebf: movaps xmmword ptr [rsp + 0x20], xmm6
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x180206ec4: cmp rcx, r9
    *(bytes<0>*)<sym> = v8694;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t700;
    *(uint8_t*)0x7fff001fee4e = t701;
    *(uint8_t*)0x7fff001fee4d = t702;
    *(uint8_t*)0x7fff001fee4c = t703;
    *(uint8_t*)0x7fff001fee4b = t704;
    *(uint8_t*)0x7fff001fee4a = t705;
    *(uint8_t*)0x7fff001fee49 = t706;
    *(uint64_t*)0x7fff001fee48 = v8879;

    // 0x18039013b: push rax
    *(uint64_t*)0x7fff001fee30 = v8734;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v8945;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t707;
    *(uint8_t*)0x7fff001fee7e = t708;
    *(uint8_t*)0x7fff001fee7d = t709;
    *(uint8_t*)0x7fff001fee7c = t710;
    *(uint8_t*)0x7fff001fee7b = t711;
    *(uint8_t*)0x7fff001fee7a = t712;
    *(uint8_t*)0x7fff001fee79 = t713;
    *(uint64_t*)0x7fff001fee78 = v8686;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v8959;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t714;
    *(uint8_t*)0x7fff001fee26 = t715;
    *(uint8_t*)0x7fff001fee25 = t716;
    *(uint8_t*)0x7fff001fee24 = t717;
    *(uint8_t*)0x7fff001fee23 = t718;
    *(uint8_t*)0x7fff001fee22 = t719;
    *(uint8_t*)0x7fff001fee21 = t720;
    *(uint64_t*)0x7fff001fee20 = v8876;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v9070;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t721;
    *(uint8_t*)0x7fff001feebe = t722;
    *(uint8_t*)0x7fff001feebd = t723;
    *(uint8_t*)0x7fff001feebc = t724;
    *(uint8_t*)0x7fff001feebb = t725;
    *(uint8_t*)0x7fff001feeba = t726;
    *(uint8_t*)0x7fff001feeb9 = t727;
    *(uint64_t*)0x7fff001feeb8 = v8694;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint64_t*)0x7fff001feec0 = v8696;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint64_t*)0x7fff001feec8 = v8698;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t728;
    *(uint8_t*)0x7fff001feee6 = t729;
    *(uint8_t*)0x7fff001feee5 = t730;
    *(uint8_t*)0x7fff001feee4 = t731;
    *(uint8_t*)0x7fff001feee3 = t732;
    *(uint8_t*)0x7fff001feee2 = t733;
    *(uint8_t*)0x7fff001feee1 = t734;
    *(uint64_t*)0x7fff001feee0 = v8891;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t735;
    *(uint8_t*)0x7fff001feefe = t736;
    *(uint8_t*)0x7fff001feefd = t737;
    *(uint8_t*)0x7fff001feefc = t738;
    *(uint8_t*)0x7fff001feefb = t739;
    *(uint8_t*)0x7fff001feefa = t740;
    *(uint8_t*)0x7fff001feef9 = t741;
    *(uint64_t*)0x7fff001feef8 = v8888;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v9086;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v9234;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint64_t*)0x7fff001fef08 = v8708;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t742;
    *(uint8_t*)0x7fff001fef36 = t743;
    *(uint8_t*)0x7fff001fef35 = t744;
    *(uint8_t*)0x7fff001fef34 = t745;
    *(uint8_t*)0x7fff001fef33 = t746;
    *(uint8_t*)0x7fff001fef32 = t747;
    *(uint8_t*)0x7fff001fef31 = t748;
    *(uint64_t*)0x7fff001fef30 = v9083;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint64_t*)0x7fff001fef38 = v8885;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t749;
    *(uint8_t*)0x7fff001fef66 = t750;
    *(uint8_t*)0x7fff001fef65 = t751;
    *(uint8_t*)0x7fff001fef64 = t752;
    *(uint8_t*)0x7fff001fef63 = t753;
    *(uint8_t*)0x7fff001fef62 = t754;
    *(uint8_t*)0x7fff001fef61 = t755;
    *(uint64_t*)0x7fff001fef60 = v8882;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t756;
    *(uint8_t*)0x7fff001fef7e = t757;
    *(uint8_t*)0x7fff001fef7d = t758;
    *(uint8_t*)0x7fff001fef7c = t759;
    *(uint8_t*)0x7fff001fef7b = t760;
    *(uint8_t*)0x7fff001fef7a = t761;
    *(uint8_t*)0x7fff001fef79 = t762;
    *(uint64_t*)0x7fff001fef78 = v8726;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v9247;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t763;
    *(uint8_t*)0x7fff001fefbe = t764;
    *(uint8_t*)0x7fff001fefbd = t765;
    *(uint8_t*)0x7fff001fefbc = t766;
    *(uint8_t*)0x7fff001fefbb = t767;
    *(uint8_t*)0x7fff001fefba = t768;
    *(uint8_t*)0x7fff001fefb9 = t769;
    *(uint64_t*)0x7fff001fefb8 = v8736;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = v8740;

    // 0x180398dc9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v9513;

    // 0x181266d16: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v9546;

    // 0x181266d24: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v9565;

    // 0x181266d36: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v9578;

    // 0x181266d48: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v9591;

    // 0x181266d5d: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v9606;

    // 0x1813055a6: push rbp
    *(uint8_t*)0x7fff001fee37 = t763;
    *(uint8_t*)0x7fff001fee36 = t764;
    *(uint8_t*)0x7fff001fee35 = t765;
    *(uint8_t*)0x7fff001fee34 = t766;
    *(uint8_t*)0x7fff001fee33 = t767;
    *(uint8_t*)0x7fff001fee32 = t768;
    *(uint8_t*)0x7fff001fee31 = t769;
    *(uint64_t*)0x7fff001fee30 = v8736;

    // 0x1813055db: mov qword ptr [rsp + 0xb8], r12
    *(uint64_t*)0x7fff001fedd8 = v9509;

    // 0x18130562c: mov qword ptr [rsp + 0x58], rdi
    *(uint64_t*)0x7fff001fed78 = v9784;

    // 0x181305679: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xe0b925cfe4704c3c;

    // 0x1813056bf: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x825a8a26e33f0628;

    // 0x1813056ca: mov dword ptr [rsp + 0x18], ecx
    *(uint32_t*)0x7fff001fed38 = 0x0;

    // 0x18130570d: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xbe7cb13f59276f03;

    // 0x18130571f: mov qword ptr [rsp + 0xa0], r10
    *(uint64_t*)0x7fff001fedc0 = v10067;

    // 0x181305737: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xcd2628aece46d6ff;

    // 0x18130573d: mov qword ptr [rsp + 0x78], rax
    *(uint64_t*)0x7fff001fed98 = v10106;

    // 0x18130574f: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xcd2628aece46d700;

    // 0x1813057c0: mov qword ptr [rsp + 0x98], rdi
    *(uint64_t*)0x7fff001fedb8 = v10260;

    // 0x1813057e8: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xb1dfeae71e988694;

    // 0x181305828: mov dword ptr [rsp + 0x38], r8d
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x18130583d: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x8697993e46c16055;

    // 0x181305847: mov dword ptr [rsp + 0x54], r10d
    *(uint32_t*)0x7fff001fed74 = 0x0;

    // 0x18130585c: mov qword ptr [rsp + 0x100], rbx
    *(uint64_t*)0x7fff001fee20 = v10189;

    // 0x181305893: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x1ecd7083e3233b01;

    // 0x18130589a: mov dword ptr [rsp + 0x50], r10d
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x1813058cf: mov qword ptr [rsp + 0x90], rcx
    *(uint64_t*)0x7fff001fedb0 = v10575;

    // 0x1813058e1: mov qword ptr [rsp + 0x108], rbx
    *(uint64_t*)0x7fff001fee28 = v10606;

    // 0x18130596a: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x23cc49f294d2a8c7;

    // 0x181305973: mov dword ptr [rsp + 0x14], edi
    *(uint32_t*)0x7fff001fed34 = 0x0;

    // 0x1813059b7: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xeae270c936fe3eed;

    // 0x1813059d1: mov qword ptr [rsp + 0x88], rbp
    *(uint64_t*)0x7fff001feda8 = v9665;

    // 0x181305a05: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x78039619299f3b40;

    // 0x181305a10: mov dword ptr [rsp + 0x4c], ebx
    *(uint32_t*)0x7fff001fed6c = 0x0;

    // 0x181305a40: mov qword ptr [rsp + 0xc8], rbx
    *(uint64_t*)0x7fff001fede8 = v11027;

    // 0x181305a52: mov qword ptr [rsp + 0xf8], r15
    *(uint64_t*)0x7fff001fee18 = v11056;

    // 0x181305a83: cmp r14, rax
    *(bytes<0>*)<sym> = 0x5902f299a9026801;

    // 0x181305a89: mov qword ptr [rsp + 0x40], rcx
    *(uint64_t*)0x7fff001fed60 = v11125;

    // 0x181305a9a: cmp r14, rax
    *(bytes<0>*)<sym> = 0x5902f299a9026802;

    // 0x181305a9d: mov qword ptr [rsp + 0x28], r14
    *(uint64_t*)0x7fff001fed48 = v9720;

    // 0x181305b25: mov qword ptr [rsp + 0x60], rbx
    *(uint64_t*)0x7fff001fed80 = v11106;

    // 0x181305b3a: mov qword ptr [rsp + 0xc0], rcx
    *(uint64_t*)0x7fff001fede0 = v11321;

    // 0x181305b58: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xdd56445a58a8184;

    // 0x181305b5f: mov qword ptr [rsp + 0x80], r10
    *(uint64_t*)0x7fff001feda0 = v11369;

    // 0x181305b6b: mov dword ptr [rsp + 0xa8], esi
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x181305bb1: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xfa88e07813b4a8ee;

    // 0x181305bb8: mov qword ptr [rsp + 0x68], r11
    *(uint64_t*)0x7fff001fed88 = v11473;

    // 0x181305bd9: mov qword ptr [rsp + 0xe8], r15
    *(uint64_t*)0x7fff001fee08 = v11231;

    // 0x181305c15: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x661b734b9dce66d3;

    // 0x181305c1c: mov qword ptr [rsp + 0x70], rsi
    *(uint64_t*)0x7fff001fed90 = v11594;

    // 0x181305c2b: mov dword ptr [rsp + 0xac], r11d
    *(uint32_t*)0x7fff001fedcc = 0x0;

    // 0x181305c70: mov qword ptr [rsp + 0xf0], r13
    *(uint64_t*)0x7fff001fee10 = v11689;

    // 0x181305d04: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xaf2fa8a511a7ec19;

    // 0x181305d49: cmp r15, rax
    *(bytes<0>*)<sym> = 0x3ffd5f6f9356f06c;

    // 0x181305d8e: cmp r15, rax
    *(bytes<0>*)<sym> = 0xb9fac1a3c7b2511a;

    // 0x181305ddc: mov qword ptr [rsp + 0xd8], rdx
    *(uint64_t*)0x7fff001fedf8 = v12096;

    // 0x181305e02: mov qword ptr [rsp + 0xd0], r13
    *(uint64_t*)0x7fff001fedf0 = v12082;

    // 0x181305e35: mov qword ptr [rsp + 0xe0], rdx
    *(uint64_t*)0x7fff001fee00 = v12229;

    // 0x181305e5d: mov qword ptr [rsp + 0x60], rdi
    *(uint64_t*)0x7fff001fed80 = v12218;

    // 0x181305e8e: mov qword ptr [rsp + 0x70], r14
    *(uint64_t*)0x7fff001fed90 = v12319;

    // 0x181305ea5: mov qword ptr [r10], rsi
    *(uint64_t*)0x7fff001fee40 = v12237;

    // 0x181305ead: mov qword ptr [r10 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t770;
    *(uint8_t*)0x7fff001fee4e = t771;
    *(uint8_t*)0x7fff001fee4d = t772;
    *(uint8_t*)0x7fff001fee4c = t773;
    *(uint8_t*)0x7fff001fee4b = t774;
    *(uint8_t*)0x7fff001fee4a = t775;
    *(uint8_t*)0x7fff001fee49 = t776;
    *(uint64_t*)0x7fff001fee48 = v12349;

    // 0x181305ecb: mov qword ptr [rsp + 0xb0], rbp
    *(uint64_t*)0x7fff001fedd0 = v11676;

    // 0x181305ed9: mov qword ptr [rsp + 0x40], r15
    *(uint64_t*)0x7fff001fed60 = v12336;

    // 0x181305ee8: mov qword ptr [r10 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t777;
    *(uint8_t*)0x7fff001fee7e = t778;
    *(uint8_t*)0x7fff001fee7d = t779;
    *(uint8_t*)0x7fff001fee7c = t780;
    *(uint8_t*)0x7fff001fee7b = t781;
    *(uint8_t*)0x7fff001fee7a = t782;
    *(uint8_t*)0x7fff001fee79 = t783;
    *(uint64_t*)0x7fff001fee78 = v12438;

    // 0x181305f4b: mov qword ptr [rsp + 0x80], rdx
    *(uint64_t*)0x7fff001feda0 = v12531;

    // 0x181305f56: mov qword ptr [rsp + 0x78], rbx
    *(uint64_t*)0x7fff001fed98 = v12546;

    // 0x181305f74: mov qword ptr [rsp + 0x68], r11
    *(uint64_t*)0x7fff001fed88 = v12577;

    // 0x181305f93: mov qword ptr [r12 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t784;
    *(uint8_t*)0x7fff001feebe = t785;
    *(uint8_t*)0x7fff001feebd = t786;
    *(uint8_t*)0x7fff001feebc = t787;
    *(uint8_t*)0x7fff001feebb = t788;
    *(uint8_t*)0x7fff001feeba = t789;
    *(uint8_t*)0x7fff001feeb9 = t790;
    *(uint64_t*)0x7fff001feeb8 = v12620;

    // 0x181305fbc: mov qword ptr [r12 + 0x170], rcx
    *(uint64_t*)0x7fff001fefb0 = v12655;

    // 0x181305fe2: mov qword ptr [rsp + 0x90], rax
    *(uint64_t*)0x7fff001fedb0 = v12701;

    // 0x181306048: mov ebp, r9d
    *(bytes<0>*)<sym> = t791;

    // 0x18130604b: shr ebp, 8
    *(bytes<0>*)<sym> = t792;

    // 0x181306050: add ebp, r14d
    *(bytes<0>*)<sym> = t793;

    // 0x181306071: mov dword ptr [rsp + 0x20], ecx
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x1813060bb: mov r10d, edx
    *(bytes<0>*)<sym> = t794;

    // 0x1813060be: shr r10d, 8
    *(bytes<0>*)<sym> = t795;

    // 0x1813060cb: add r10d, r14d
    *(bytes<0>*)<sym> = t796;

    // 0x1813060f9: mov dword ptr [rsp + 0x34], edi
    *(uint32_t*)0x7fff001fed54 = 0x0;

    // 0x181306129: mov dword ptr [rsp + 0x3c], ecx
    *(uint32_t*)0x7fff001fed5c = 0x0;

    // 0x18130613a: mov dword ptr [rsp + 0x58], eax
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x18130618b: mov eax, r9d
    *(bytes<0>*)<sym> = t791;

    // 0x181306195: mov ebx, eax
    *(bytes<0>*)<sym> = t797;

    // 0x1813061c8: mov dword ptr [rsp + 0x10], edi
    *(uint32_t*)0x7fff001fed30 = 0x0;

    // 0x1813061df: mov eax, edx
    *(bytes<0>*)<sym> = t794;

    // 0x1813061ee: mov r10d, eax
    *(bytes<0>*)<sym> = t798;

    // 0x18130620f: mov edi, eax
    *(bytes<0>*)<sym> = t799;

    // 0x181306247: mov word ptr [r12 + 0x199], r11w
    *(uint16_t*)0x7fff001fefd9 = 0x8471;

    // 0x181306273: mov dword ptr [rsp + 0x1c], r15d
    *(uint32_t*)0x7fff001fed3c = 0x0;

    // 0x181306291: sub r9d, r13d
    *(bytes<0>*)<sym> = t800;

    // 0x181306294: add r9d, eax
    *(bytes<0>*)<sym> = t801;

    // 0x1813062b2: mov dword ptr [rsp + 8], ebx
    *(uint32_t*)0x7fff001fed28 = 0x0;

    // 0x1813062db: sub edx, r9d
    *(bytes<0>*)<sym> = t802;

    // 0x1813062e2: add edx, eax
    *(bytes<0>*)<sym> = t803;

    // 0x181306317: mov dword ptr [r12 + 0x19c], eax
    *(uint32_t*)0x7fff001fefdc = 0x1d8b6bd1;

    // 0x18130643b: mov word ptr [r12 + 0x1a1], r10w
    *(uint16_t*)0x7fff001fefe1 = 0x40cb;

    // 0x1813064c7: mov dword ptr [r12 + 0x1a4], eax
    *(uint32_t*)0x7fff001fefe4 = 0x5f92c3b4;

    // 0x18130659a: mov word ptr [r12 + 0x1a9], r8w
    *(uint16_t*)0x7fff001fefe9 = 0xec41;

    // 0x181306603: mov dword ptr [r12 + 0x1ac], edi
    *(uint32_t*)0x7fff001fefec = 0xea578b09;

    // 0x18130669f: mov word ptr [r12 + 0x1b1], r9w
    *(uint16_t*)0x7fff001feff1 = 0xbd8b;

    // 0x1813066ca: mov dword ptr [r12 + 0x1b4], eax
    *(uint32_t*)0x7fff001feff4 = 0xf98e651f;

    // 0x180d4016b: push rbp
    *(uint8_t*)0x7fff001fee37 = t804;
    *(uint8_t*)0x7fff001fee36 = t805;
    *(uint8_t*)0x7fff001fee35 = t806;
    *(uint8_t*)0x7fff001fee34 = t807;
    *(uint8_t*)0x7fff001fee33 = t808;
    *(uint8_t*)0x7fff001fee32 = t809;
    *(uint8_t*)0x7fff001fee31 = t810;
    *(uint64_t*)0x7fff001fee30 = v15462;

    // 0x180d4018e: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t811;
    *(uint8_t*)0x7fff001fed66 = t812;
    *(uint8_t*)0x7fff001fed65 = t813;
    *(uint8_t*)0x7fff001fed64 = t814;
    *(uint8_t*)0x7fff001fed63 = t815;
    *(uint8_t*)0x7fff001fed62 = t816;
    *(uint8_t*)0x7fff001fed61 = t817;
    *(uint64_t*)0x7fff001fed60 = v15493;

    // 0x180d401a9: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x20fc3a605e7f2e64;

    // 0x180d401d9: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t818;
    *(uint8_t*)0x7fff001fee26 = t819;
    *(uint8_t*)0x7fff001fee25 = t820;
    *(uint8_t*)0x7fff001fee24 = t821;
    *(uint8_t*)0x7fff001fee23 = t822;
    *(uint8_t*)0x7fff001fee22 = t823;
    *(uint8_t*)0x7fff001fee21 = t824;
    *(uint64_t*)0x7fff001fee20 = v15558;

    // 0x180d401f7: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v15588;

    // 0x180d4021b: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t825;
    *(uint8_t*)0x7fff001fed86 = t826;
    *(uint8_t*)0x7fff001fed85 = t827;
    *(uint8_t*)0x7fff001fed84 = t828;
    *(uint8_t*)0x7fff001fed83 = t829;
    *(uint8_t*)0x7fff001fed82 = t830;
    *(uint8_t*)0x7fff001fed81 = t831;
    *(uint64_t*)0x7fff001fed80 = v15489;

    // 0x180d4022e: mov edi, edx
    *(bytes<0>*)<sym> = t832;

    // 0x180d40230: or edi, esi
    *(bytes<0>*)<sym> = t833;

    // 0x180d40232: sub edx, edi
    *(bytes<0>*)<sym> = t834;

    // 0x180d40234: add edx, esi
    *(bytes<0>*)<sym> = t835;

    // 0x180d4024a: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t836;
    *(uint8_t*)0x7fff001fee06 = t837;
    *(uint8_t*)0x7fff001fee05 = t838;
    *(uint8_t*)0x7fff001fee04 = t839;
    *(uint8_t*)0x7fff001fee03 = t840;
    *(uint8_t*)0x7fff001fee02 = t841;
    *(uint8_t*)0x7fff001fee01 = t842;
    *(uint64_t*)0x7fff001fee00 = v15709;

    // 0x180d40278: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v15506;

    // 0x180d4038c: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t843;
    *(uint8_t*)0x7fff001fee26 = t844;
    *(uint8_t*)0x7fff001fee25 = t845;
    *(uint8_t*)0x7fff001fee24 = t846;
    *(uint8_t*)0x7fff001fee23 = t847;
    *(uint8_t*)0x7fff001fee22 = t848;
    *(uint8_t*)0x7fff001fee21 = t849;
    *(uint64_t*)0x7fff001fee20 = v16061;

    // 0x180d40398: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v16076;

    // 0x180d403b2: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t850;
    *(uint8_t*)0x7fff001fed9e = t851;
    *(uint8_t*)0x7fff001fed9d = t852;
    *(uint8_t*)0x7fff001fed9c = t853;
    *(uint8_t*)0x7fff001fed9b = t854;
    *(uint8_t*)0x7fff001fed9a = t855;
    *(uint8_t*)0x7fff001fed99 = t856;
    *(uint64_t*)0x7fff001fed98 = v16095;

    // 0x180d403b9: mov qword ptr [rbp - 0xa8], rbx
    *(uint64_t*)0x7fff001fed88 = v15525;

    // 0x180d403c4: mov qword ptr [rbp - 0xb8], r14
    *(uint64_t*)0x7fff001fed78 = v16125;

    // 0x180d403cf: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t857;
    *(uint8_t*)0x7fff001fee0e = t858;
    *(uint8_t*)0x7fff001fee0d = t859;
    *(uint8_t*)0x7fff001fee0c = t860;
    *(uint8_t*)0x7fff001fee0b = t861;
    *(uint8_t*)0x7fff001fee0a = t862;
    *(uint8_t*)0x7fff001fee09 = t863;
    *(uint64_t*)0x7fff001fee08 = v16140;

    // 0x180d403d7: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v16155;

    // 0x180d403df: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = t864;
    *(uint8_t*)0x7fff001fedde = t865;
    *(uint8_t*)0x7fff001feddd = t866;
    *(uint8_t*)0x7fff001feddc = t867;
    *(uint8_t*)0x7fff001feddb = t868;
    *(uint8_t*)0x7fff001fedda = t869;
    *(uint8_t*)0x7fff001fedd9 = t870;
    *(uint64_t*)0x7fff001fedd8 = v16170;

    // 0x180d403e6: mov qword ptr [rbp - 0x168], r13
    *(uint8_t*)0x7fff001feccf = 0x85;
    *(uint8_t*)0x7fff001fecce = 0x86;
    *(uint8_t*)0x7fff001feccd = 0x5e;
    *(uint8_t*)0x7fff001feccc = 0x99;
    *(uint8_t*)0x7fff001feccb = 0x6e;
    *(uint8_t*)0x7fff001fecca = 0x9e;
    *(uint8_t*)0x7fff001fecc9 = 0x29;
    *(uint64_t*)0x7fff001fecc8 = v16185;

    // 0x180d40402: mov dword ptr [rbp - 0x1c], ebx
    *(uint32_t*)0x7fff001fee14 = 0x0;

    // 0x180d40440: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xe0478423e147b23f;

    // 0x180d4044a: mov dword ptr [rbp - 0xc8], esi
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x180d404ad: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v16426;

    // 0x180d404cb: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x72241849c7e75f39;

    // 0x180d404d2: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v16479;

    // 0x180d404e0: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v16492;

    // 0x180d4051f: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xe213026ba056c07c;

    // 0x180d40526: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v16582;

    // 0x180d40577: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x60279db0f8f88e68;

    // 0x180d4057e: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v16690;

    // 0x180d405bc: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = 0xa1;
    *(uint8_t*)0x7fff001fecd6 = 0xb0;
    *(uint8_t*)0x7fff001fecd5 = 0xd;
    *(uint8_t*)0x7fff001fecd4 = 0x97;
    *(uint8_t*)0x7fff001fecd3 = 0x70;
    *(uint8_t*)0x7fff001fecd2 = 0xb3;
    *(uint8_t*)0x7fff001fecd1 = 0xd3;
    *(uint64_t*)0x7fff001fecd0 = v16763;

    // 0x180d405dc: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v16803;

    // 0x180d405f7: cmp r11, rax
    *(bytes<0>*)<sym> = 0x96f24057259a75dc;

    // 0x180d4061a: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x4e;
    *(uint8_t*)0x7fff001fed32 = 0x84;
    *(uint8_t*)0x7fff001fed31 = 0x71;
    *(uint64_t*)0x7fff001fed30 = v16867;

    // 0x180d4068c: mov qword ptr [rbp - 0x138], rbx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v16856;

    // 0x180d40699: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v17014;

    // 0x180d406b4: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xc1056d65f63f42fa;

    // 0x180d406f6: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x7595551c2524fce5;

    // 0x180d4073f: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xc519dafd8c712f4b;

    // 0x180d407af: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x7abb597ff374cf3d;

    // 0x180d407f3: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x4b867aa87613a5d8;

    // 0x180d40835: cmp r9, rax
    *(bytes<0>*)<sym> = 0x57bbac4a7ad3198;

    // 0x180d408ae: mov dword ptr [rbp - 0xec], r8d
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint32_t*)0x7fff001fed44 = 0x1;

    // 0x180d408b8: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v17634;

    // 0x180d408c3: mov qword ptr [rbp - 0xa0], r15
    *(uint64_t*)0x7fff001fed90 = v17036;

    // 0x180d408ea: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x47d63576f7c0d558;

    // 0x180d408f3: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v17705;

    // 0x180d40923: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v17762;

    // 0x180d4092f: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t871;
    *(uint8_t*)0x7fff001fedae = t872;
    *(uint8_t*)0x7fff001fedad = t873;
    *(uint8_t*)0x7fff001fedac = t874;
    *(uint8_t*)0x7fff001fedab = t875;
    *(uint8_t*)0x7fff001fedaa = t876;
    *(uint8_t*)0x7fff001feda9 = t877;
    *(uint64_t*)0x7fff001feda8 = v17775;

    // 0x180d4093b: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x7f;
    *(uint8_t*)0x7fff001fed2a = 0xff;
    *(uint8_t*)0x7fff001fed29 = 0xb6;
    *(uint64_t*)0x7fff001fed28 = v17788;

    // 0x180d40942: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v13598;

    // 0x180d4094e: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t878;
    *(uint8_t*)0x7fff001fedf6 = t879;
    *(uint8_t*)0x7fff001fedf5 = t880;
    *(uint8_t*)0x7fff001fedf4 = t881;
    *(uint8_t*)0x7fff001fedf3 = t882;
    *(uint8_t*)0x7fff001fedf2 = t883;
    *(uint8_t*)0x7fff001fedf1 = t884;
    *(uint64_t*)0x7fff001fedf0 = v17812;

    // 0x180d4095a: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v17825;

    // 0x180d40966: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t885;
    *(uint8_t*)0x7fff001fed3e = t886;
    *(uint8_t*)0x7fff001fed3d = t887;
    *(uint8_t*)0x7fff001fed3c = t888;
    *(uint8_t*)0x7fff001fed3b = t889;
    *(uint8_t*)0x7fff001fed3a = t890;
    *(uint8_t*)0x7fff001fed39 = t891;
    *(uint64_t*)0x7fff001fed38 = v17838;

    // 0x180d40975: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v17851;

    // 0x180d4098b: mov qword ptr [rcx + r10], r12
    *(uint8_t*)0x1bf = 0x0;
    *(uint8_t*)0x1be = 0x0;
    *(uint8_t*)0x1bd = 0x0;
    *(uint8_t*)0x1bc = 0x0;
    *(uint8_t*)0x1bb = 0x0;
    *(uint8_t*)0x1ba = 0x0;
    *(uint8_t*)0x1b9 = 0x0;
    *(uint64_t*)0x1b8 = v17868;

    // 0x180d409a3: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x1bca92d11039212d;

    // 0x180d409bb: mov qword ptr [rbp - 0x148], rbx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v17722;

    // 0x180d409e5: mov qword ptr [r12 + r10], rcx
    *(uint8_t*)0x7fff001ff02f = t892;
    *(uint8_t*)0x7fff001ff02e = t893;
    *(uint8_t*)0x7fff001ff02d = t894;
    *(uint8_t*)0x7fff001ff02c = t895;
    *(uint8_t*)0x7fff001ff02b = t896;
    *(uint8_t*)0x7fff001ff02a = t897;
    *(uint8_t*)0x7fff001ff029 = t898;
    *(uint64_t*)0x7fff001ff028 = v17966;

    // 0x180d40a08: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x8a59c6f38e664b5d;

    // 0x180d40a44: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0xf2;
    *(uint8_t*)0x7fff001fed7e = 0x4;
    *(uint8_t*)0x7fff001fed7d = 0x3f;
    *(uint8_t*)0x7fff001fed7c = 0x20;
    *(uint8_t*)0x7fff001fed7b = 0x17;
    *(uint8_t*)0x7fff001fed7a = 0x6f;
    *(uint8_t*)0x7fff001fed79 = 0x9f;
    *(uint64_t*)0x7fff001fed78 = v18094;

    // 0x180d40a5b: mov qword ptr [rbp - 0x78], r15
    *(uint64_t*)0x7fff001fedb8 = v17677;

    // 0x180d40a75: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v18163;

    // 0x180d40a81: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v18185;

    // 0x180d40b58: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v18418;

    // 0x180d40ba3: cmp r8, rax
    *(bytes<0>*)<sym> = 0x27f7d3f90c74a70b;

    // 0x180d40bad: mov qword ptr [rax + r15], r9
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v18220;

    // 0x180d40bb4: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v18220;

    // 0x180d40c52: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v18620;

    // 0x180d40c59: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0xcc;
    *(uint8_t*)0x7fff001fedde = 0x6d;
    *(uint8_t*)0x7fff001feddd = 0xaa;
    *(uint8_t*)0x7fff001feddc = 0x8b;
    *(uint8_t*)0x7fff001feddb = 0xf0;
    *(uint8_t*)0x7fff001fedda = 0xa6;
    *(uint8_t*)0x7fff001fedd9 = 0xd;
    *(uint64_t*)0x7fff001fedd8 = v18744;

    // 0x180d40c75: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v18774;

    // 0x180d40c9d: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v18804;

    // 0x180d40ca8: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v18822;

    // 0x180d40d22: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = t899;
    *(uint8_t*)0x7fff001fedf6 = t900;
    *(uint8_t*)0x7fff001fedf5 = t901;
    *(uint8_t*)0x7fff001fedf4 = t902;
    *(uint8_t*)0x7fff001fedf3 = t903;
    *(uint8_t*)0x7fff001fedf2 = t904;
    *(uint8_t*)0x7fff001fedf1 = t905;
    *(uint64_t*)0x7fff001fedf0 = v18965;

    // 0x180d40dbe: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v19035;

    // 0x180d40e1e: imul ecx, r11d
    *(bytes<0>*)<sym> = t906;

    // 0x180d40e2d: and r9d, edi
    *(bytes<0>*)<sym> = t907;

    // 0x180d40e37: lea r11d, [rcx + rdx]
    *(bytes<0>*)<sym> = t908;

    // 0x180d40e3b: and r11d, edi
    *(bytes<0>*)<sym> = t909;

    // 0x180d40e47: shr eax, 0xf
    *(bytes<0>*)<sym> = t910;

    // 0x180d40e4d: and r14d, edi
    *(bytes<0>*)<sym> = t911;

    // 0x180d40e52: cmp r9w, r11w
    *(bytes<0>*)<sym> = t912;

    // 0x180d40e59: add r10d, ebx
    *(bytes<0>*)<sym> = t913;

    // 0x180d40e5c: add eax, r10d
    *(bytes<0>*)<sym> = t914;

    // 0x180d40e5f: and edi, eax
    *(bytes<0>*)<sym> = t915;

    // 0x180d40e61: shl eax, 0xf
    *(bytes<0>*)<sym> = t916;

    // 0x180d40e64: or eax, r11d
    *(bytes<0>*)<sym> = t917;

    // 0x180d40e6e: shr ecx, 0x1e
    *(bytes<0>*)<sym> = t918;

    // 0x180d40e74: cmp r14w, di
    *(bytes<0>*)<sym> = t919;

    // 0x180d40e7c: test r10d, 0x7fff
    *(bytes<0>*)<sym> = t920;

    // 0x180d40e8f: movzx ecx, bl
    *(bytes<0>*)<sym> = t921;
    *(bytes<0>*)<sym> = t922;

    // 0x180d40e92: shl ecx, 0x1e
    *(bytes<0>*)<sym> = t923;

    // 0x180d40e95: and eax, 0x3fffffff
    *(bytes<0>*)<sym> = t924;

    // 0x180d40e9a: or eax, ecx
    *(bytes<0>*)<sym> = t925;

    // 0x180d40f8a: mov qword ptr [rax], rcx
    *(uint64_t*)0x7fff001fee40 = v19713;

    // 0x180d40f8d: mov qword ptr [rax + 0x38], r12
    *(uint8_t*)0x7fff001fee7f = t926;
    *(uint8_t*)0x7fff001fee7e = t927;
    *(uint8_t*)0x7fff001fee7d = t928;
    *(uint8_t*)0x7fff001fee7c = t929;
    *(uint8_t*)0x7fff001fee7b = t930;
    *(uint8_t*)0x7fff001fee7a = t931;
    *(uint8_t*)0x7fff001fee79 = t932;
    *(uint64_t*)0x7fff001fee78 = v18910;

    // 0x180d40f95: mov qword ptr [rax + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t933;
    *(uint8_t*)0x7fff001feebe = t934;
    *(uint8_t*)0x7fff001feebd = t935;
    *(uint8_t*)0x7fff001feebc = t936;
    *(uint8_t*)0x7fff001feebb = t937;
    *(uint8_t*)0x7fff001feeba = t938;
    *(uint8_t*)0x7fff001feeb9 = t939;
    *(uint64_t*)0x7fff001feeb8 = v19737;

    // 0x180d40f99: mov qword ptr [rax + 0x80], r13
    *(uint8_t*)0x7fff001feec7 = t940;
    *(uint8_t*)0x7fff001feec6 = t941;
    *(uint8_t*)0x7fff001feec5 = t942;
    *(uint8_t*)0x7fff001feec4 = t943;
    *(uint8_t*)0x7fff001feec3 = t944;
    *(uint8_t*)0x7fff001feec2 = t945;
    *(uint8_t*)0x7fff001feec1 = t946;
    *(uint64_t*)0x7fff001feec0 = v19037;

    // 0x180d40fa0: mov qword ptr [rax + 0xb8], r8
    *(uint8_t*)0x7fff001feeff = t947;
    *(uint8_t*)0x7fff001feefe = t948;
    *(uint8_t*)0x7fff001feefd = t949;
    *(uint8_t*)0x7fff001feefc = t950;
    *(uint8_t*)0x7fff001feefb = t951;
    *(uint8_t*)0x7fff001feefa = t952;
    *(uint8_t*)0x7fff001feef9 = t953;
    *(uint64_t*)0x7fff001feef8 = v19142;

    // 0x180d40fa7: mov qword ptr [rax + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = t954;
    *(uint8_t*)0x7fff001fef0e = t955;
    *(uint8_t*)0x7fff001fef0d = t956;
    *(uint8_t*)0x7fff001fef0c = t957;
    *(uint8_t*)0x7fff001fef0b = t958;
    *(uint8_t*)0x7fff001fef0a = t959;
    *(uint8_t*)0x7fff001fef09 = t960;
    *(uint64_t*)0x7fff001fef08 = v19208;

    // 0x180d40fc0: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t961;
    *(uint8_t*)0x7fff001fedf6 = t962;
    *(uint8_t*)0x7fff001fedf5 = t963;
    *(uint8_t*)0x7fff001fedf4 = t964;
    *(uint8_t*)0x7fff001fedf3 = t965;
    *(uint8_t*)0x7fff001fedf2 = t966;
    *(uint8_t*)0x7fff001fedf1 = t967;
    *(uint64_t*)0x7fff001fedf0 = v19794;

    // 0x180d40fdc: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v19818;

    // 0x180d41010: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v19859;

    // 0x180d41032: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x49;
    *(uint8_t*)0x7fff001feda6 = 0x8b;
    *(uint8_t*)0x7fff001feda5 = 0x79;
    *(uint8_t*)0x7fff001feda4 = 0x59;
    *(uint8_t*)0x7fff001feda3 = 0xe4;
    *(uint8_t*)0x7fff001feda2 = 0xcb;
    *(uint8_t*)0x7fff001feda1 = 0xc9;
    *(uint64_t*)0x7fff001feda0 = v19894;

    // 0x180d41044: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v19925;

    // 0x180d4105d: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v19958;

    // 0x180d41064: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0xb6;
    *(uint8_t*)0x7fff001fedb6 = 0x74;
    *(uint8_t*)0x7fff001fedb5 = 0x86;
    *(uint8_t*)0x7fff001fedb4 = 0xa6;
    *(uint8_t*)0x7fff001fedb3 = 0x1b;
    *(uint8_t*)0x7fff001fedb2 = 0x34;
    *(uint8_t*)0x7fff001fedb1 = 0x36;
    *(uint64_t*)0x7fff001fedb0 = v19973;

    // 0x180d4107d: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x6e;
    *(uint8_t*)0x7fff001fedbe = 0x78;
    *(uint8_t*)0x7fff001fedbd = 0x3f;
    *(uint8_t*)0x7fff001fedbc = 0x1d;
    *(uint8_t*)0x7fff001fedbb = 0x66;
    *(uint8_t*)0x7fff001fedba = 0xe0;
    *(uint8_t*)0x7fff001fedb9 = 0x97;
    *(uint64_t*)0x7fff001fedb8 = v20004;

    // 0x180d41100: mov dword ptr [rbp - 0x20], eax
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x180d4111c: mov ebx, ecx
    *(bytes<0>*)<sym> = t968;

    // 0x180d41121: mov eax, ebx
    *(bytes<0>*)<sym> = t969;

    // 0x180d41126: lea edx, [rsi + rax]
    *(bytes<0>*)<sym> = t970;

    // 0x180d41129: mov dword ptr [rbp - 0x38], edx
    *(uint8_t*)0x7fff001fedfb = t971;
    *(uint8_t*)0x7fff001fedfa = t972;
    *(uint8_t*)0x7fff001fedf9 = t973;
    *(uint32_t*)0x7fff001fedf8 = v20214;

    // 0x180d41143: mov r13d, edx
    *(bytes<0>*)<sym> = t974;

    // 0x180d4116c: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v20326;

    // 0x180d41178: mov dword ptr [rbp - 0x10], edi
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x180d41181: mov eax, esi
    *(bytes<0>*)<sym> = t975;

    // 0x180d41199: mov eax, ebx
    *(bytes<0>*)<sym> = t976;

    // 0x180d4119e: mov ebx, eax
    *(bytes<0>*)<sym> = t977;

    // 0x180d411b3: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x5c;
    *(uint8_t*)0x7fff001fed76 = 0xfa;
    *(uint8_t*)0x7fff001fed75 = 0x74;
    *(uint8_t*)0x7fff001fed74 = 0x47;
    *(uint8_t*)0x7fff001fed73 = 0x8a;
    *(uint8_t*)0x7fff001fed72 = 0x86;
    *(uint8_t*)0x7fff001fed71 = 0x54;
    *(uint64_t*)0x7fff001fed70 = v20432;

    // 0x180d411f1: mov qword ptr [rbp - 0xc8], rsi
    *(uint64_t*)0x7fff001fed68 = v20508;

    // 0x180d4123c: mov qword ptr [r10 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t978;
    *(uint8_t*)0x7fff001fef66 = t979;
    *(uint8_t*)0x7fff001fef65 = t980;
    *(uint8_t*)0x7fff001fef64 = t981;
    *(uint8_t*)0x7fff001fef63 = t982;
    *(uint8_t*)0x7fff001fef62 = t983;
    *(uint8_t*)0x7fff001fef61 = t984;
    *(uint64_t*)0x7fff001fef60 = v20583;

    // 0x180d4127a: mov qword ptr [r10 + 0x170], rsi
    *(uint64_t*)0x7fff001fefb0 = v20657;

    // 0x180d412ae: mov qword ptr [r10 + 0x190], rdi
    *(uint64_t*)0x7fff001fefd0 = v20706;

    // 0x180d412ca: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v20751;

    // 0x180d41320: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v20855;

    // 0x180d41347: mov byte ptr [r10 + 0x19f], al
    *(uint8_t*)0x7fff001fefdf = t985;
    *(uint8_t*)0x7fff001fefdf = t985;

    // 0x180d4134e: mov dword ptr [r10 + 0x199], ecx
    *(uint8_t*)0x7fff001fefdc = t986;
    *(uint8_t*)0x7fff001fefdb = t987;
    *(uint8_t*)0x7fff001fefda = t988;
    *(uint8_t*)0x7fff001fefd9 = t989;
    *(uint32_t*)0x7fff001fefd9 = t990;

    // 0x180d41359: mov word ptr [r10 + 0x19d], cx
    *(uint8_t*)0x7fff001fefde = t991;
    *(uint8_t*)0x7fff001fefdd = t992;
    *(uint16_t*)0x7fff001fefdd = t993;

    // 0x180d41370: mov esi, eax
    *(bytes<0>*)<sym> = t994;

    // 0x180d413b5: lea r10d, [rsi + r14]
    *(bytes<0>*)<sym> = t995;

    // 0x180d4144f: mov dword ptr [r12 + 0x1a1], ecx
    *(uint32_t*)0x7fff001fefe1 = 0x1803ecc;

    // 0x180d4145b: mov word ptr [r12 + 0x1a5], cx
    *(uint16_t*)0x7fff001fefe5 = 0x0;

    // 0x180d414f1: mov dword ptr [r12 + 0x1a9], esi
    *(uint32_t*)0x7fff001fefe9 = 0x13d874eb;

    // 0x180d414fd: mov word ptr [r12 + 0x1ad], si
    *(uint16_t*)0x7fff001fefed = 0xb46;

    // 0x180d4152f: mov eax, r13d
    *(bytes<0>*)<sym> = t996;

    // 0x180d41554: mov word ptr [r12 + 0x1b5], si
    *(uint16_t*)0x7fff001feff5 = 0x537b;

    // 0x180d41561: mov dword ptr [r12 + 0x1b1], eax
    *(uint32_t*)0x7fff001feff1 = 0x906bb1ce;

    // 0x1803e37f8: call 0x180206fa8
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x37;
    *(uint64_t*)0x7fff001feff8 = 0x1803e37fd;

    // 0x180206fa8: push r15
    *(uint8_t*)0x7fff001feff7 = t997;
    *(uint8_t*)0x7fff001feff6 = t998;
    *(uint8_t*)0x7fff001feff5 = t999;
    *(uint8_t*)0x7fff001feff4 = t1000;
    *(uint8_t*)0x7fff001feff3 = t1001;
    *(uint8_t*)0x7fff001feff2 = t1002;
    *(uint8_t*)0x7fff001feff1 = t1003;
    *(uint64_t*)0x7fff001feff0 = v21722;

    // 0x180206faa: push r14
    *(uint8_t*)0x7fff001fefef = t1004;
    *(uint8_t*)0x7fff001fefee = t1005;
    *(uint8_t*)0x7fff001fefed = t1006;
    *(uint8_t*)0x7fff001fefec = t1007;
    *(uint8_t*)0x7fff001fefeb = t1008;
    *(uint8_t*)0x7fff001fefea = t1009;
    *(uint8_t*)0x7fff001fefe9 = t1010;
    *(uint64_t*)0x7fff001fefe8 = v21726;

    // 0x180206fac: push r13
    *(uint8_t*)0x7fff001fefe7 = t1011;
    *(uint8_t*)0x7fff001fefe6 = t1012;
    *(uint8_t*)0x7fff001fefe5 = t1013;
    *(uint8_t*)0x7fff001fefe4 = t1014;
    *(uint8_t*)0x7fff001fefe3 = t1015;
    *(uint8_t*)0x7fff001fefe2 = t1016;
    *(uint8_t*)0x7fff001fefe1 = t1017;
    *(uint64_t*)0x7fff001fefe0 = v21746;

    // 0x180206fae: push r12
    *(uint64_t*)0x7fff001fefd8 = v21736;

    // 0x180206fb0: push rsi
    *(uint8_t*)0x7fff001fefd7 = t1018;
    *(uint8_t*)0x7fff001fefd6 = t1019;
    *(uint8_t*)0x7fff001fefd5 = t1020;
    *(uint8_t*)0x7fff001fefd4 = t1021;
    *(uint8_t*)0x7fff001fefd3 = t1022;
    *(uint8_t*)0x7fff001fefd2 = t1023;
    *(uint8_t*)0x7fff001fefd1 = t1024;
    *(uint64_t*)0x7fff001fefd0 = v21742;

    // 0x180206fb1: push rdi
    *(uint8_t*)0x7fff001fefcf = t1025;
    *(uint8_t*)0x7fff001fefce = t1026;
    *(uint8_t*)0x7fff001fefcd = t1027;
    *(uint8_t*)0x7fff001fefcc = t1028;
    *(uint8_t*)0x7fff001fefcb = t1029;
    *(uint8_t*)0x7fff001fefca = t1030;
    *(uint8_t*)0x7fff001fefc9 = t1031;
    *(uint64_t*)0x7fff001fefc8 = v21700;

    // 0x180206fb2: push rbp
    *(uint8_t*)0x7fff001fefc7 = t1032;
    *(uint8_t*)0x7fff001fefc6 = t1033;
    *(uint8_t*)0x7fff001fefc5 = t1034;
    *(uint8_t*)0x7fff001fefc4 = t1035;
    *(uint8_t*)0x7fff001fefc3 = t1036;
    *(uint8_t*)0x7fff001fefc2 = t1037;
    *(uint8_t*)0x7fff001fefc1 = t1038;
    *(uint64_t*)0x7fff001fefc0 = v21756;

    // 0x180206fb3: push rbx
    *(uint8_t*)0x7fff001fefbf = t1039;
    *(uint8_t*)0x7fff001fefbe = t1040;
    *(uint8_t*)0x7fff001fefbd = t1041;
    *(uint8_t*)0x7fff001fefbc = t1042;
    *(uint8_t*)0x7fff001fefbb = t1043;
    *(uint8_t*)0x7fff001fefba = t1044;
    *(uint8_t*)0x7fff001fefb9 = t1045;
    *(uint64_t*)0x7fff001fefb8 = v21734;

    // 0x180206ff9: test r15, r15
    *(bytes<0>*)<sym> = 0x0;

    // 0x18020716b: mov qword ptr [rsi], rbp
    *(uint8_t*)0x7 = t1046;
    *(uint8_t*)0x6 = t1047;
    *(uint8_t*)0x5 = t1048;
    *(uint8_t*)0x4 = t1049;
    *(uint8_t*)0x3 = t1050;
    *(uint8_t*)0x2 = t1051;
    *(uint8_t*)0x1 = t1052;
    *(uint64_t*)0x0 = v21944;

    // 0x180207175: mov qword ptr [rsi + 8], r14
    *(uint8_t*)0xf = t1053;
    *(uint8_t*)0xe = t1054;
    *(uint8_t*)0xd = t1055;
    *(uint8_t*)0xc = t1056;
    *(uint8_t*)0xb = t1057;
    *(uint8_t*)0xa = t1058;
    *(uint8_t*)0x9 = t1059;
    *(uint64_t*)0x8 = v21969;

    // 0x180207180: mov qword ptr [rsi + 0x10], r13
    *(uint8_t*)0x17 = t1060;
    *(uint8_t*)0x16 = t1061;
    *(uint8_t*)0x15 = t1062;
    *(uint8_t*)0x14 = t1063;
    *(uint8_t*)0x13 = t1064;
    *(uint8_t*)0x12 = t1065;
    *(uint8_t*)0x11 = t1066;
    *(uint64_t*)0x10 = v21995;

    // 0x1803e3805: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x38;
    *(uint64_t*)0x7fff001fee38 = 0x1803e380a;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t1067;
    *(uint8_t*)0x7fff001fee4e = t1068;
    *(uint8_t*)0x7fff001fee4d = t1069;
    *(uint8_t*)0x7fff001fee4c = t1070;
    *(uint8_t*)0x7fff001fee4b = t1071;
    *(uint8_t*)0x7fff001fee4a = t1072;
    *(uint8_t*)0x7fff001fee49 = t1073;
    *(uint64_t*)0x7fff001fee48 = v22028;

    // 0x18039013b: push rax
    *(uint64_t*)0x7fff001fee30 = v21890;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v22097;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee60 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v21916;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee88 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint8_t*)0x7fff001fee2f = 0x94;
    *(uint8_t*)0x7fff001fee2e = 0xd0;
    *(uint8_t*)0x7fff001fee2d = 0x49;
    *(uint8_t*)0x7fff001fee2c = 0xbb;
    *(uint8_t*)0x7fff001fee2b = 0x13;
    *(uint8_t*)0x7fff001fee2a = 0x31;
    *(uint8_t*)0x7fff001fee29 = 0x11;
    *(uint64_t*)0x7fff001fee28 = v22111;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t1074;
    *(uint8_t*)0x7fff001fee26 = t1075;
    *(uint8_t*)0x7fff001fee25 = t1076;
    *(uint8_t*)0x7fff001fee24 = t1077;
    *(uint8_t*)0x7fff001fee23 = t1078;
    *(uint8_t*)0x7fff001fee22 = t1079;
    *(uint8_t*)0x7fff001fee21 = t1080;
    *(uint64_t*)0x7fff001fee20 = v22022;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v22222;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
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

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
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

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v21909;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t1081;
    *(uint8_t*)0x7fff001feec6 = t1082;
    *(uint8_t*)0x7fff001feec5 = t1083;
    *(uint8_t*)0x7fff001feec4 = t1084;
    *(uint8_t*)0x7fff001feec3 = t1085;
    *(uint8_t*)0x7fff001feec2 = t1086;
    *(uint8_t*)0x7fff001feec1 = t1087;
    *(uint64_t*)0x7fff001feec0 = v21716;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v21718;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t1088;
    *(uint8_t*)0x7fff001feee6 = t1089;
    *(uint8_t*)0x7fff001feee5 = t1090;
    *(uint8_t*)0x7fff001feee4 = t1091;
    *(uint8_t*)0x7fff001feee3 = t1092;
    *(uint8_t*)0x7fff001feee2 = t1093;
    *(uint8_t*)0x7fff001feee1 = t1094;
    *(uint64_t*)0x7fff001feee0 = v22043;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feef0 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t1095;
    *(uint8_t*)0x7fff001feefe = t1096;
    *(uint8_t*)0x7fff001feefd = t1097;
    *(uint8_t*)0x7fff001feefc = t1098;
    *(uint8_t*)0x7fff001feefb = t1099;
    *(uint8_t*)0x7fff001feefa = t1100;
    *(uint8_t*)0x7fff001feef9 = t1101;
    *(uint64_t*)0x7fff001feef8 = v22040;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v22238;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v22386;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = v21888;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t1102;
    *(uint8_t*)0x7fff001fef36 = t1103;
    *(uint8_t*)0x7fff001fef35 = t1104;
    *(uint8_t*)0x7fff001fef34 = t1105;
    *(uint8_t*)0x7fff001fef33 = t1106;
    *(uint8_t*)0x7fff001fef32 = t1107;
    *(uint8_t*)0x7fff001fef31 = t1108;
    *(uint64_t*)0x7fff001fef30 = v22235;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v22034;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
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

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t1109;
    *(uint8_t*)0x7fff001fef66 = t1110;
    *(uint8_t*)0x7fff001fef65 = t1111;
    *(uint8_t*)0x7fff001fef64 = t1112;
    *(uint8_t*)0x7fff001fef63 = t1113;
    *(uint8_t*)0x7fff001fef62 = t1114;
    *(uint8_t*)0x7fff001fef61 = t1115;
    *(uint64_t*)0x7fff001fef60 = v22031;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t1116;
    *(uint8_t*)0x7fff001fef7e = t1117;
    *(uint8_t*)0x7fff001fef7d = t1118;
    *(uint8_t*)0x7fff001fef7c = t1119;
    *(uint8_t*)0x7fff001fef7b = t1120;
    *(uint8_t*)0x7fff001fef7a = t1121;
    *(uint8_t*)0x7fff001fef79 = t1122;
    *(uint64_t*)0x7fff001fef78 = v22037;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint8_t*)0x7fff001fefb7 = 0x94;
    *(uint8_t*)0x7fff001fefb6 = 0xd0;
    *(uint8_t*)0x7fff001fefb5 = 0x49;
    *(uint8_t*)0x7fff001fefb4 = 0xbb;
    *(uint8_t*)0x7fff001fefb3 = 0x13;
    *(uint8_t*)0x7fff001fefb2 = 0x31;
    *(uint8_t*)0x7fff001fefb1 = 0x11;
    *(uint64_t*)0x7fff001fefb0 = v22399;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t1123;
    *(uint8_t*)0x7fff001fefbe = t1124;
    *(uint8_t*)0x7fff001fefbd = t1125;
    *(uint8_t*)0x7fff001fefbc = t1126;
    *(uint8_t*)0x7fff001fefbb = t1127;
    *(uint8_t*)0x7fff001fefba = t1128;
    *(uint8_t*)0x7fff001fefb9 = t1129;
    *(uint64_t*)0x7fff001fefb8 = v22025;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v21760;

    // 0x1803e3814: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v22665;

    // 0x180de52a2: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x9d;
    *(uint8_t*)0x7fff001fee46 = 0x79;
    *(uint8_t*)0x7fff001fee45 = 0x3d;
    *(uint8_t*)0x7fff001fee44 = 0xed;
    *(uint8_t*)0x7fff001fee43 = 0xef;
    *(uint8_t*)0x7fff001fee42 = 0x46;
    *(uint8_t*)0x7fff001fee41 = 0xfd;
    *(uint64_t*)0x7fff001fee40 = v22698;

    // 0x180de52b0: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xdf;
    *(uint8_t*)0x7fff001fefde = 0x60;
    *(uint8_t*)0x7fff001fefdd = 0xf5;
    *(uint8_t*)0x7fff001fefdc = 0x8e;
    *(uint8_t*)0x7fff001fefdb = 0x3e;
    *(uint8_t*)0x7fff001fefda = 0x30;
    *(uint8_t*)0x7fff001fefd9 = 0x69;
    *(uint64_t*)0x7fff001fefd8 = v22717;

    // 0x180de52c2: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x9a;
    *(uint8_t*)0x7fff001fefe6 = 0xb3;
    *(uint8_t*)0x7fff001fefe5 = 0xdd;
    *(uint8_t*)0x7fff001fefe4 = 0x37;
    *(uint8_t*)0x7fff001fefe3 = 0xd5;
    *(uint8_t*)0x7fff001fefe2 = 0xab;
    *(uint8_t*)0x7fff001fefe1 = 0x87;
    *(uint64_t*)0x7fff001fefe0 = v22730;

    // 0x180de52d4: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = 0x2;
    *(uint8_t*)0x7fff001fefee = 0xc6;
    *(uint8_t*)0x7fff001fefed = 0x2a;
    *(uint8_t*)0x7fff001fefec = 0xa7;
    *(uint8_t*)0x7fff001fefeb = 0xff;
    *(uint8_t*)0x7fff001fefea = 0xa3;
    *(uint8_t*)0x7fff001fefe9 = 0xd2;
    *(uint64_t*)0x7fff001fefe8 = v22743;

    // 0x180de52e9: mov qword ptr [r12 + 0x1b0], rdx
    *(uint8_t*)0x7fff001feff7 = 0x67;
    *(uint8_t*)0x7fff001feff6 = 0xf7;
    *(uint8_t*)0x7fff001feff5 = 0x33;
    *(uint8_t*)0x7fff001feff4 = 0x46;
    *(uint8_t*)0x7fff001feff3 = 0x87;
    *(uint8_t*)0x7fff001feff2 = 0xc1;
    *(uint8_t*)0x7fff001feff1 = 0x52;
    *(uint64_t*)0x7fff001feff0 = v22758;

    // 0x180eff09a: push rbp
    *(uint8_t*)0x7fff001fee37 = t1123;
    *(uint8_t*)0x7fff001fee36 = t1124;
    *(uint8_t*)0x7fff001fee35 = t1125;
    *(uint8_t*)0x7fff001fee34 = t1126;
    *(uint8_t*)0x7fff001fee33 = t1127;
    *(uint8_t*)0x7fff001fee32 = t1128;
    *(uint8_t*)0x7fff001fee31 = t1129;
    *(uint64_t*)0x7fff001fee30 = v22025;

    // 0x180eff0d4: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t1130;
    *(uint8_t*)0x7fff001fee16 = t1131;
    *(uint8_t*)0x7fff001fee15 = t1132;
    *(uint8_t*)0x7fff001fee14 = t1133;
    *(uint8_t*)0x7fff001fee13 = t1134;
    *(uint8_t*)0x7fff001fee12 = t1135;
    *(uint8_t*)0x7fff001fee11 = t1136;
    *(uint64_t*)0x7fff001fee10 = v22819;

    // 0x180eff0f4: cmp r14, rax
    *(bytes<0>*)<sym> = 0xefa6eebdfc50959d;

    // 0x180eff0fa: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v22890;

    // 0x180eff10a: cmp r14, rax
    *(bytes<0>*)<sym> = 0xefa6eebdfc50959e;

    // 0x180eff110: mov dword ptr [rbp - 0xc], edx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint32_t*)0x7fff001fee24 = 0x0;

    // 0x180eff11f: cmp r14, rax
    *(bytes<0>*)<sym> = 0x273f30cee4511fe2;

    // 0x180eff132: cmp r14, rax
    *(bytes<0>*)<sym> = 0x273f30cee4511fe1;

    // 0x180eff135: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = 0x67;
    *(uint8_t*)0x7fff001fee0e = 0xf7;
    *(uint8_t*)0x7fff001fee0d = 0x33;
    *(uint8_t*)0x7fff001fee0c = 0x46;
    *(uint8_t*)0x7fff001fee0b = 0x87;
    *(uint8_t*)0x7fff001fee0a = 0xc1;
    *(uint8_t*)0x7fff001fee09 = 0x52;
    *(uint64_t*)0x7fff001fee08 = v22823;

    // 0x180eff14b: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = t1137;
    *(uint8_t*)0x7fff001fed96 = t1138;
    *(uint8_t*)0x7fff001fed95 = t1139;
    *(uint8_t*)0x7fff001fed94 = t1140;
    *(uint8_t*)0x7fff001fed93 = t1141;
    *(uint8_t*)0x7fff001fed92 = t1142;
    *(uint8_t*)0x7fff001fed91 = t1143;
    *(uint64_t*)0x7fff001fed90 = v22994;

    // 0x180eff1e6: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0x9a;
    *(uint8_t*)0x7fff001fed6e = 0xb3;
    *(uint8_t*)0x7fff001fed6d = 0xdd;
    *(uint8_t*)0x7fff001fed6c = 0x37;
    *(uint8_t*)0x7fff001fed6b = 0xd5;
    *(uint8_t*)0x7fff001fed6a = 0xab;
    *(uint8_t*)0x7fff001fed69 = 0x87;
    *(uint64_t*)0x7fff001fed68 = v22821;

    // 0x180eff218: mov qword ptr [rbp - 0x178], r9
    *(uint8_t*)0x7fff001fecbf = 0xa5;
    *(uint8_t*)0x7fff001fecbe = 0xcd;
    *(uint8_t*)0x7fff001fecbd = 0xae;
    *(uint8_t*)0x7fff001fecbc = 0x81;
    *(uint8_t*)0x7fff001fecbb = 0xa6;
    *(uint8_t*)0x7fff001fecba = 0xc6;
    *(uint8_t*)0x7fff001fecb9 = 0xe2;
    *(uint64_t*)0x7fff001fecb8 = v23240;

    // 0x180eff281: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xbb718b1124ae6212;

    // 0x180eff299: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v23378;

    // 0x180eff309: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x31500f56cb57b2eb;

    // 0x180eff34d: cmp r8, rax
    *(bytes<0>*)<sym> = 0x7136757f1ea16219;

    // 0x180eff356: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v23602;

    // 0x180eff39a: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xe72c0677d163b8e0;
```
