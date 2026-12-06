# Devirtualized pseudocode — chain driver_1403d9bd7

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d9bd7` |
| seed | `0x363265a41af07d0d` |
| insns_emulated | `1954` |
| expected_insns | `1020` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1403a2c59` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1689 |
| raw mem_writes | 2405 |
| stmts after lifting | 4092 |
| constant-only writes before fold | 2127 |
| constant-only writes after fold  | 2127 |
| byte-stores coalesced | 247 |
| stmts killed by DCE | 1557 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.12 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001ff0d0
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v4710 * v4746)
    t2 = (v4752 >> 0x38)
    t3 = (v4761 * v2805)
    t4 = (v4767 >> 0x1c)
    t5 = zext<?>(v4778)
    t6 = zext<?>(v4781)
    t7 = zext<?>(v4789)
    t8 = zext<?>(v4792)
    t9 = zext<?>(v4800)
   t10 = zext<?>(v4803)
   t11 = zext<?>(v4811)
   t12 = zext<?>(v4814)
   t13 = concat(0x0, (((~(v4831) & ~(v4835)) == 1) ? 0x1 : 0x0))
   t14 = zext<?>(v4839)
   t15 = zext<?>(v4848)
   t16 = zext<?>(v4859)
   t17 = concat(extract<63:8>(v4782), (((~(v4869) & ~(v4873)) == 1) ? 0x1 : 0x0))
   t18 = concat(extract<63:8>(v4840), ((v4882 == 1) ? 0x1 : 0x0))
   t19 = concat(0x0, ((((~(v4831) & ~(v4835)) == 1) ? 0x1 : 0x0) & ((v4882 == 1) ? 0x1 : 0x0)))
   t20 = concat(0x0, (((((~(v4831) & ~(v4835)) == 1) ? 0x1 : 0x0) & ((v4882 == 1) ? 0x1 : 0x0)) | (((~(v4869) & ~(v4873)) == 1) ? 0x1 : 0x0)))
   t21 = concat(0x0, ((((((~(v4831) & ~(v4835)) == 1) ? 0x1 : 0x0) & ((v4882 == 1) ? 0x1 : 0x0)) | (((~(v4869) & ~(v4873)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v4754)))
   t22 = zext<?>(v4908)
   t23 = zext<?>(v4917)
   t24 = zext<?>(v4925)
   t25 = concat(0x0, (((~(v4942) & ~(v4946)) == 1) ? 0x1 : 0x0))
   t26 = zext<?>(v4950)
   t27 = zext<?>(v4953)
   t28 = zext<?>(v4961)
   t29 = concat(0xfffff, (((~(v4971) & ~(v4975)) == 1) ? 0x1 : 0x0))
   t30 = concat(0x0, ((((~(v4942) & ~(v4946)) == 1) ? 0x1 : 0x0) | (((~(v4971) & ~(v4975)) == 1) ? 0x1 : 0x0)))
   t31 = concat(0x0, (((((~(v4942) & ~(v4946)) == 1) ? 0x1 : 0x0) | (((~(v4971) & ~(v4975)) == 1) ? 0x1 : 0x0)) + ((((((~(v4831) & ~(v4835)) == 1) ? 0x1 : 0x0) & ((v4882 == 1) ? 0x1 : 0x0)) | (((~(v4869) & ~(v4873)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v4754))))
   t32 = concat(0x0, ((((((~(v4942) & ~(v4946)) == 1) ? 0x1 : 0x0) | (((~(v4971) & ~(v4975)) == 1) ? 0x1 : 0x0)) + ((((((~(v4831) & ~(v4835)) == 1) ? 0x1 : 0x0) & ((v4882 == 1) ? 0x1 : 0x0)) | (((~(v4869) & ~(v4873)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v4754))) - 0x1))
   t33 = concat(0x0, (((((((~(v4942) & ~(v4946)) == 1) ? 0x1 : 0x0) | (((~(v4971) & ~(v4975)) == 1) ? 0x1 : 0x0)) + ((((((~(v4831) & ~(v4835)) == 1) ? 0x1 : 0x0) & ((v4882 == 1) ? 0x1 : 0x0)) | (((~(v4869) & ~(v4873)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v4754))) - 0x1) >> 0x7))
   t34 = (v4990 + v4746)
   t35 = (v5038 >> 0x3f)
   t36 = zext<?>(v5047)
   t37 = concat(extract<63:8>(v5048), (extract<7:0>(v5040) & (((((((~(v4942) & ~(v4946)) == 1) ? 0x1 : 0x0) | (((~(v4971) & ~(v4975)) == 1) ? 0x1 : 0x0)) + ((((((~(v4831) & ~(v4835)) == 1) ? 0x1 : 0x0) & ((v4882 == 1) ? 0x1 : 0x0)) | (((~(v4869) & ~(v4873)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v4754))) - 0x1) >> 0x7)))
   t38 = concat(extract<63:8>(v5048), ((extract<7:0>(v5040) & (((((((~(v4942) & ~(v4946)) == 1) ? 0x1 : 0x0) | (((~(v4971) & ~(v4975)) == 1) ? 0x1 : 0x0)) + ((((((~(v4831) & ~(v4835)) == 1) ? 0x1 : 0x0) & ((v4882 == 1) ? 0x1 : 0x0)) | (((~(v4869) & ~(v4873)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v4754))) - 0x1) >> 0x7)) ^ (((((((~(v4942) & ~(v4946)) == 1) ? 0x1 : 0x0) | (((~(v4971) & ~(v4975)) == 1) ? 0x1 : 0x0)) + ((((((~(v4831) & ~(v4835)) == 1) ? 0x1 : 0x0) & ((v4882 == 1) ? 0x1 : 0x0)) | (((~(v4869) & ~(v4873)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v4754))) - 0x1) >> 0x7)))
   t39 = (v4849 << 0x1c)
   t40 = (v4815 | v5064)
   t41 = (v5078 & v5071)
   t42 = zext<?>(v5088)
   t43 = (v5089 << 0x38)
   t44 = (v5080 | v5091)
   t45 = (v5107 ^ v5105)
   t46 = (v5109 * v5105)
   t47 = (v5120 >> 0x3c)
   t48 = (v5129 >> 0x20)
   t49 = (v5131 >> (zext<64>(extract<7:0>(v5122)) & 0x3f))
   t50 = (v5147 ^ v5145)
   t51 = (v5149 * v5145)
   t52 = (v5160 >> 0x3c)
   t53 = (v5169 >> 0x20)
   t54 = (v5171 >> (zext<64>(extract<7:0>(v5162)) & 0x3f))
   t55 = (v5138 ^ v5116)
   t56 = (v5185 * v5105)
   t57 = (v5178 ^ v5156)
   t58 = (v5196 * v5145)
   t59 = (v5192 ^ v5203)
   t60 = (v5214 ^ v5207)
   t61 = (v5225 ^ v5223)
   t62 = (v5227 * v5223)
   t63 = (v5238 >> 0x3c)
   t64 = (v5247 >> 0x20)
   t65 = (v5249 >> (zext<64>(extract<7:0>(v5240)) & 0x3f))
   t66 = (v5256 ^ v5234)
   t67 = (v5263 * v5223)
   t68 = (v5270 ^ v5203)
   t69 = (v5281 ^ v5274)
   t70 = (v5283 | v5216)
   t71 = (v5098 ^ v5297)
   t72 = (v5299 * v5297)
   t73 = (v5310 >> 0x3c)
   t74 = (v5319 >> 0x20)
   t75 = (v5321 >> (zext<64>(extract<7:0>(v5312)) & 0x3f))
   t76 = (v5328 ^ v5306)
   t77 = (v5335 * v5297)
   t78 = (v5342 ^ v5203)
   t79 = (v5353 ^ v5346)
   t80 = (v5355 | v5290)
   t81 = concat(extract<63:8>(v5116), ((v5367 == 0) ? 0x1 : 0x0))
   t82 = concat(extract<63:8>(v5048), ~(((extract<7:0>(v5040) & (((((((~(v4942) & ~(v4946)) == 1) ? 0x1 : 0x0) | (((~(v4971) & ~(v4975)) == 1) ? 0x1 : 0x0)) + ((((((~(v4831) & ~(v4835)) == 1) ? 0x1 : 0x0) & ((v4882 == 1) ? 0x1 : 0x0)) | (((~(v4869) & ~(v4873)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v4754))) - 0x1) >> 0x7)) ^ (((((((~(v4942) & ~(v4946)) == 1) ? 0x1 : 0x0) | (((~(v4971) & ~(v4975)) == 1) ? 0x1 : 0x0)) + ((((((~(v4831) & ~(v4835)) == 1) ? 0x1 : 0x0) & ((v4882 == 1) ? 0x1 : 0x0)) | (((~(v4869) & ~(v4873)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v4754))) - 0x1) >> 0x7))))
   t83 = concat(extract<63:8>(v5116), (((v5367 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v5040) & (((((((~(v4942) & ~(v4946)) == 1) ? 0x1 : 0x0) | (((~(v4971) & ~(v4975)) == 1) ? 0x1 : 0x0)) + ((((((~(v4831) & ~(v4835)) == 1) ? 0x1 : 0x0) & ((v4882 == 1) ? 0x1 : 0x0)) | (((~(v4869) & ~(v4873)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v4754))) - 0x1) >> 0x7)) ^ (((((((~(v4942) & ~(v4946)) == 1) ? 0x1 : 0x0) | (((~(v4971) & ~(v4975)) == 1) ? 0x1 : 0x0)) + ((((((~(v4831) & ~(v4835)) == 1) ? 0x1 : 0x0) & ((v4882 == 1) ? 0x1 : 0x0)) | (((~(v4869) & ~(v4873)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v4754))) - 0x1) >> 0x7)))))
   t84 = concat(extract<63:8>(v5040), (extract<7:0>(v5040) & (((v5367 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v5040) & (((((((~(v4942) & ~(v4946)) == 1) ? 0x1 : 0x0) | (((~(v4971) & ~(v4975)) == 1) ? 0x1 : 0x0)) + ((((((~(v4831) & ~(v4835)) == 1) ? 0x1 : 0x0) & ((v4882 == 1) ? 0x1 : 0x0)) | (((~(v4869) & ~(v4873)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v4754))) - 0x1) >> 0x7)) ^ (((((((~(v4942) & ~(v4946)) == 1) ? 0x1 : 0x0) | (((~(v4971) & ~(v4975)) == 1) ? 0x1 : 0x0)) + ((((((~(v4831) & ~(v4835)) == 1) ? 0x1 : 0x0) & ((v4882 == 1) ? 0x1 : 0x0)) | (((~(v4869) & ~(v4873)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v4754))) - 0x1) >> 0x7))))))
   t85 = zext<?>(v5675)
   t86 = (v6189 & v6185)
   t87 = (v6191 + v6191)
   t88 = (v6187 + v6185)
   t89 = (v6206 - v6198)
   t90 = (v6208 & v6218)
   t91 = (v6210 & v6218)
   t92 = (v6234 >> 0x29)
   t93 = (v6243 >> 0x28)
   t94 = zext<?>(v6252)
   t95 = concat(0x0, (((~(v6269) & ~(v6273)) == 1) ? 0x1 : 0x0))
   t96 = zext<?>(v6277)
   t97 = zext<?>(v6293)
   t98 = zext<?>(v6302)
   t99 = zext<?>(v6311)
  t100 = (v6312 << 0x29)
  t101 = (v6320 | v6227)
  t102 = (v6351 * v6353)
  t103 = (v6353 - v6327)
  t104 = (v6327 + v6367)
  t105 = (v4763 - v6380)
  t106 = (v6359 - v6394)
  t107 = (v6355 - v6380)
  t108 = -(v6380)
  t109 = concat(extract<63:8>(v6380), 0x1)
  t110 = concat(extract<63:8>(v5676), (v5674 ^ 0x1))
  t111 = concat(extract<63:8>(v5676), ((v5674 ^ 0x1) | 0x1))
  t112 = zext<?>(v6644)
  t113 = zext<?>(v6649)
  t114 = (v6664 * v6657)
  t115 = (v6670 + v6666)
  t116 = (v6672 * v2920)
  t117 = (v6187 - v6327)
  t118 = (v6742 + v6327)
  t119 = (v6831 * v6657)
  t120 = (v6837 + v6833)
  t121 = (v6839 * v2992)
  t122 = (v7011 * v6657)
  t123 = (v7017 + v7013)
  t124 = (v7019 * v3018)
  t125 = (v7207 * v7203)
  t126 = (v7203 + v7209)
  t127 = (v7213 + 0x1)
  t128 = (v7205 * v7260)
  t129 = (v7260 + v7266)
  t130 = (v7274 + 0x1)
  t131 = (v7291 - v7258)
  t132 = (v7318 + v7310)
  t133 = (v7404 * v7406)
  t134 = (v8941 ^ v8939)
  t135 = (v8943 * v8939)
  t136 = (v8954 >> 0x3c)
  t137 = (v8963 >> 0x20)
  t138 = (v8965 >> (zext<64>(extract<7:0>(v8956)) & 0x3f))
  t139 = (v8972 ^ v8950)
  t140 = (v8988 ^ v8986)
  t141 = (v8990 * v8986)
  t142 = (v9001 >> 0x3c)
  t143 = (v9010 >> 0x20)
  t144 = (v9012 >> (zext<64>(extract<7:0>(v9003)) & 0x3f))
  t145 = (v8979 * v8939)
  t146 = (v9019 ^ v8997)
  t147 = (v9030 * v8986)
  t148 = (v9026 ^ v9037)
  t149 = (v9050 ^ v9048)
  t150 = (v9063 * v9048)
  t151 = (v9074 >> 0x3c)
  t152 = (v9083 >> 0x20)
  t153 = (v9085 >> (zext<64>(extract<7:0>(v9076)) & 0x3f))
  t154 = (v9099 ^ v9041)
  t155 = (v9092 ^ v9070)
  t156 = (v9108 * v9048)
  t157 = (v9115 ^ v9037)
  t158 = (v9126 ^ v9119)
  t159 = (v9128 | v9101)
  t160 = (v9144 ^ v9142)
  t161 = (v9146 * v9142)
  t162 = (v9157 >> 0x3c)
  t163 = (v9166 >> 0x20)
  t164 = (v9168 >> (zext<64>(extract<7:0>(v9159)) & 0x3f))
  t165 = (v9175 ^ v9153)
  t166 = (v9182 * v9142)
  t167 = (v9189 ^ v9037)
  t168 = (v9200 ^ v9193)
  t169 = (v9202 | v9135)
  t170 = concat(0x0, ((v9252 == 1) ? 0x1 : 0x0))
  t171 = zext<?>(v9312)
  t172 = (v9230 | v9313)
  t173 = -(v9338)
  t174 = (v9340 * v9331)
  t175 = (v9348 + v9338)
  t176 = (v9338 ^ v9360)
  t177 = (v9362 * v9360)
  t178 = (v9373 >> 0x3c)
  t179 = (v9382 >> 0x20)
  t180 = (v9384 >> (zext<64>(extract<7:0>(v9375)) & 0x3f))
  t181 = (v9391 ^ v9369)
  t182 = (v9398 * v9360)
  t183 = (v9405 ^ v9037)
  t184 = (v9416 + v9409)
  t185 = (v9426 - v9434)
  t186 = (v9444 + v9436)
  t187 = (v9446 * v9482)
  t188 = (v9474 + v9484)
  t189 = (v9498 * v9331)
  t190 = (v9506 + v9496)
  t191 = -(v9540)
  t192 = (v9542 * v9331)
  t193 = (v9550 + v9540)
  t194 = -(v9584)
  t195 = (v9586 * v9331)
  t196 = (v9594 + v9584)
  t197 = (v9619 - v9617)
  t198 = (v9621 * v9331)
  t199 = (v9629 + v9617)
  t200 = -(v9652)
  t201 = (v9654 * v9331)
  t202 = (v9662 + v9652)
  t203 = -(v9685)
  t204 = (v9687 * v9331)
  t205 = (v9695 + v9685)
  t206 = -(v9718)
  t207 = (v9722 * v9331)
  t208 = (v9730 + v9718)
  t209 = (v9418 * v9482)
  t210 = (v9812 + v9796)
  t211 = (v9839 * v9331)
  t212 = (v9841 + v9800)
  t213 = (v9853 + v9845)
  t214 = (v9855 + v9488)
  t215 = zext<?>(v10029)
  t216 = zext<?>(v10120)
  t217 = zext<?>(v10181)
  t218 = zext<?>(v10212)
  t219 = zext<?>(v10243)
  t220 = zext<?>(v10424)
  t221 = zext<?>(v10515)
  t222 = zext<?>(v10546)
  t223 = zext<?>(v10577)
  t224 = zext<?>(v10668)
  t225 = (v10721 + v10719)
  t226 = (v10742 + v10719)
  t227 = (v10723 + 0x140003dc3)
  t228 = (v10771 + v10763)
  t229 = concat(0x0, (((~(v10820) & ~(v10824)) == 1) ? 0x1 : 0x0))
  t230 = (v10828 ^ v10807)
  t231 = (v10830 + v10850)
  t232 = (v10866 + v10858)
  t233 = (v10876 ^ v10807)
  t234 = (v10885 + v10878)
  t235 = (v10906 ^ v10807)
  t236 = (v10908 + v10850)
  t237 = (v10923 + v10915)
  t238 = (v10944 ^ v10807)
  t239 = (v10946 + v10850)
  t240 = (v10961 + v10953)
  t241 = (v10982 ^ v10807)
  t242 = (v10984 + v10850)
  t243 = (v10999 + v10991)
  t244 = (v11009 ^ v10807)
  t245 = (v11011 + v10850)
  t246 = (v11026 + v11018)
  t247 = (v11047 ^ v10807)
  t248 = (v11049 + v10850)
  t249 = (v11064 + v11056)
  t250 = (v11085 ^ v10807)
  t251 = (v11087 + v10850)
  t252 = (v11102 + v11094)
  t253 = (v11123 ^ v10807)
  t254 = (v11125 + v10850)
  t255 = (v11140 + v11132)
  t256 = (v11161 ^ v10807)
  t257 = (v11163 + v10850)
  t258 = (v11222 + v11170)
  t259 = (v10868 * v10826)
  t260 = (v11475 * v10826)
  t261 = (v11492 * v10826)
  t262 = (v11001 * v10826)
  t263 = (v11524 * v10826)
  t264 = (v11530 * v10826)
  t265 = (v11547 * v10826)
  t266 = (v11564 * v10826)
  t267 = (v11224 * v10826)
  t268 = (v11836 ^ v11834)
  t269 = (v11838 * v11834)
  t270 = (v11849 >> 0x3c)
  t271 = (v11858 >> 0x20)
  t272 = (v11860 >> (zext<64>(extract<7:0>(v11851)) & 0x3f))
  t273 = (v11867 ^ v11845)
  t274 = (v11883 ^ v11881)
  t275 = (v11885 * v11881)
  t276 = (v11896 >> 0x3c)
  t277 = (v11905 >> 0x20)
  t278 = (v11907 >> (zext<64>(extract<7:0>(v11898)) & 0x3f))
  t279 = (v11874 * v11834)
  t280 = (v11914 ^ v11892)
  t281 = (v11925 * v11881)
  t282 = (v11921 ^ v11932)
  t283 = (v11945 ^ v11943)
  t284 = (v11958 * v11943)
  t285 = (v11969 >> 0x3c)
  t286 = (v11978 >> 0x20)
  t287 = (v11980 >> (zext<64>(extract<7:0>(v11971)) & 0x3f))
  t288 = (v11994 ^ v11936)
  t289 = (v11987 ^ v11965)
  t290 = (v12003 * v11943)
  t291 = (v12010 ^ v11932)
  t292 = (v12021 ^ v12014)
  t293 = (v12023 | v11996)
  t294 = (v12039 ^ v12037)
  t295 = (v12041 * v12037)
  t296 = (v12052 >> 0x3c)
  t297 = (v12061 >> 0x20)
  t298 = (v12063 >> (zext<64>(extract<7:0>(v12054)) & 0x3f))
  t299 = (v12070 ^ v12048)
  t300 = (v12077 * v12037)
  t301 = (v12084 ^ v11932)
  t302 = (v12095 ^ v12088)
  t303 = zext<?>(v12106)
  t304 = concat(extract<63:8>(v12107), ((((~(v10820) & ~(v10824)) == 1) ? 0x1 : 0x0) & v10845))
  t305 = zext<?>(v12127)
  t306 = (v12118 * v12128)
  t307 = (v12097 | v12030)
  t308 = concat(0x0, ((v12150 == 1) ? 0x1 : 0x0))
  t309 = zext<?>(v12210)
  t310 = (v12128 | v12211)
  t311 = (v12177 - v12236)
  t312 = (v12238 * v12229)
  t313 = (v12246 + v12236)
  t314 = (v12236 ^ v12258)
  t315 = (v12260 * v12258)
  t316 = (v12271 >> 0x3c)
  t317 = (v12280 >> 0x20)
  t318 = (v12282 >> (zext<64>(extract<7:0>(v12273)) & 0x3f))
  t319 = (v12289 ^ v12267)
  t320 = (v12296 * v12258)
  t321 = (v12303 ^ v11932)
  t322 = (v12314 + v12307)
  t323 = (v12324 - v12332)
  t324 = (v12342 + v12334)
  t325 = (v12354 + v12332)
  t326 = (v12370 + v12362)
  t327 = (v12344 * v12380)
  t328 = (v12372 + v12382)
  t329 = (v12181 - v12394)
  t330 = (v12396 * v12229)
  t331 = (v12404 + v12394)
  t332 = (v12189 - v12438)
  t333 = (v12440 * v12229)
  t334 = (v12448 + v12438)
  t335 = (v12185 - v12482)
  t336 = (v12484 * v12229)
  t337 = (v12492 + v12482)
  t338 = (v12519 * v12229)
  t339 = (v12160 - v12550)
  t340 = (v12552 * v12229)
  t341 = (v12560 + v12550)
  t342 = (v12156 - v12583)
  t343 = (v12585 * v12229)
  t344 = (v12593 + v12583)
  t345 = (v12618 - v12616)
  t346 = (v12620 * v12229)
  t347 = (v12628 + v12616)
  t348 = (v12664 ^ v10807)
  t349 = (v12673 + v12666)
  t350 = (v12316 * v12380)
  t351 = (v12352 + v12698)
  t352 = (v12708 + v12700)
  t353 = (v12710 + v12694)
  t354 = (v12737 * v12229)
  t355 = (v12739 + v12698)
  t356 = (v12751 + v12743)
  t357 = (v12753 + v12386)
  t358 = extract<63:56>(v2048)
  t359 = extract<55:48>(v2048)
  t360 = extract<47:40>(v2048)
  t361 = extract<39:32>(v2048)
  t362 = extract<31:24>(v2048)
  t363 = extract<23:16>(v2048)
  t364 = extract<15:8>(v2048)
  t365 = extract<63:56>(v2050)
  t366 = extract<55:48>(v2050)
  t367 = extract<47:40>(v2050)
  t368 = extract<39:32>(v2050)
  t369 = extract<31:24>(v2050)
  t370 = extract<23:16>(v2050)
  t371 = extract<15:8>(v2050)
  t372 = extract<63:56>(v2054)
  t373 = extract<55:48>(v2054)
  t374 = extract<47:40>(v2054)
  t375 = extract<39:32>(v2054)
  t376 = extract<31:24>(v2054)
  t377 = extract<23:16>(v2054)
  t378 = extract<15:8>(v2054)
  t379 = extract<63:56>(v2058)
  t380 = extract<55:48>(v2058)
  t381 = extract<47:40>(v2058)
  t382 = extract<39:32>(v2058)
  t383 = extract<31:24>(v2058)
  t384 = extract<23:16>(v2058)
  t385 = extract<15:8>(v2058)
  t386 = extract<63:56>(v2056)
  t387 = extract<55:48>(v2056)
  t388 = extract<47:40>(v2056)
  t389 = extract<39:32>(v2056)
  t390 = extract<31:24>(v2056)
  t391 = extract<23:16>(v2056)
  t392 = extract<15:8>(v2056)
  t393 = extract<63:56>(v2051)
  t394 = extract<55:48>(v2051)
  t395 = extract<47:40>(v2051)
  t396 = extract<39:32>(v2051)
  t397 = extract<31:24>(v2051)
  t398 = extract<23:16>(v2051)
  t399 = extract<15:8>(v2051)
  t400 = extract<63:56>(v2053)
  t401 = extract<55:48>(v2053)
  t402 = extract<47:40>(v2053)
  t403 = extract<39:32>(v2053)
  t404 = extract<31:24>(v2053)
  t405 = extract<23:16>(v2053)
  t406 = extract<15:8>(v2053)
  t407 = extract<63:56>(v2055)
  t408 = extract<55:48>(v2055)
  t409 = extract<47:40>(v2055)
  t410 = extract<39:32>(v2055)
  t411 = extract<31:24>(v2055)
  t412 = extract<23:16>(v2055)
  t413 = extract<15:8>(v2055)
  t414 = extract<63:56>(v2057)
  t415 = extract<55:48>(v2057)
  t416 = extract<47:40>(v2057)
  t417 = extract<39:32>(v2057)
  t418 = extract<31:24>(v2057)
  t419 = extract<23:16>(v2057)
  t420 = extract<15:8>(v2057)
  t421 = extract<63:56>(v2403)
  t422 = extract<55:48>(v2403)
  t423 = extract<47:40>(v2403)
  t424 = extract<39:32>(v2403)
  t425 = extract<31:24>(v2403)
  t426 = extract<23:16>(v2403)
  t427 = extract<15:8>(v2403)
  t428 = extract<63:56>(v2059)
  t429 = extract<55:48>(v2059)
  t430 = extract<47:40>(v2059)
  t431 = extract<39:32>(v2059)
  t432 = extract<31:24>(v2059)
  t433 = extract<23:16>(v2059)
  t434 = extract<15:8>(v2059)
  t435 = extract<63:56>(v2049)
  t436 = extract<55:48>(v2049)
  t437 = extract<47:40>(v2049)
  t438 = extract<39:32>(v2049)
  t439 = extract<31:24>(v2049)
  t440 = extract<23:16>(v2049)
  t441 = extract<15:8>(v2049)
  t442 = extract<63:56>(v2805)
  t443 = extract<55:48>(v2805)
  t444 = extract<47:40>(v2805)
  t445 = extract<39:32>(v2805)
  t446 = extract<31:24>(v2805)
  t447 = extract<23:16>(v2805)
  t448 = extract<15:8>(v2805)
  t449 = extract<63:56>(v2920)
  t450 = extract<55:48>(v2920)
  t451 = extract<47:40>(v2920)
  t452 = extract<39:32>(v2920)
  t453 = extract<31:24>(v2920)
  t454 = extract<23:16>(v2920)
  t455 = extract<15:8>(v2920)
  t456 = extract<63:56>(v2953)
  t457 = extract<55:48>(v2953)
  t458 = extract<47:40>(v2953)
  t459 = extract<39:32>(v2953)
  t460 = extract<31:24>(v2953)
  t461 = extract<23:16>(v2953)
  t462 = extract<15:8>(v2953)
  t463 = extract<63:56>(v2992)
  t464 = extract<55:48>(v2992)
  t465 = extract<47:40>(v2992)
  t466 = extract<39:32>(v2992)
  t467 = extract<31:24>(v2992)
  t468 = extract<23:16>(v2992)
  t469 = extract<15:8>(v2992)
  t470 = extract<63:56>(v3018)
  t471 = extract<55:48>(v3018)
  t472 = extract<47:40>(v3018)
  t473 = extract<39:32>(v3018)
  t474 = extract<31:24>(v3018)
  t475 = extract<23:16>(v3018)
  t476 = extract<15:8>(v3018)
  t477 = extract<63:56>(v3044)
  t478 = extract<55:48>(v3044)
  t479 = extract<47:40>(v3044)
  t480 = extract<39:32>(v3044)
  t481 = extract<31:24>(v3044)
  t482 = extract<23:16>(v3044)
  t483 = extract<15:8>(v3044)
  t484 = extract<63:56>(v3057)
  t485 = extract<55:48>(v3057)
  t486 = extract<47:40>(v3057)
  t487 = extract<39:32>(v3057)
  t488 = extract<31:24>(v3057)
  t489 = extract<23:16>(v3057)
  t490 = extract<15:8>(v3057)
  t491 = extract<31:0>(v4769)
  t492 = (v4778 & 0xfffffff)
  t493 = extract<31:0>(v4748)
  t494 = (v4789 & 0xfffffff)
  t495 = extract<31:0>(v4763)
  t496 = (v4800 >> 0x1c)
  t497 = extract<31:0>((v4748 + v4763))
  t498 = (v4811 & 0xfffffff)
  t499 = (v4792 - v4814)
  t500 = (v4803 + extract<31:0>(v4837))
  t501 = (extract<31:0>(v4769) + v4839)
  t502 = (v4848 & 0xfffffff)
  t503 = (v4781 - v4859)
  t504 = (extract<31:0>(v4748) + extract<31:0>(v4763))
  t505 = (v4908 - 0x1)
  t506 = (v4917 & 0xfffffff)
  t507 = (v4814 - v4925)
  t508 = extract<31:0>((v4948 + v4849))
  t509 = (v4950 - 0x1)
  t510 = (v4953 & 0xfffffff)
  t511 = (v4859 - v4961)
  t512 = extract<31:0>(v5040)
  t513 = ((((((~(v4831) & ~(v4835)) == 1) ? 0x1 : 0x0) & ((v4882 == 1) ? 0x1 : 0x0)) | (((~(v4869) & ~(v4873)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v4754))
  t514 = zext<?>(v5087)
  t515 = zext<?>(v5674)
  t516 = (extract<31:0>(v6245) & 0x6c8e6a)
  t517 = (v6227 - v6220)
  t518 = (extract<31:0>(v6275) | v6252)
  t519 = (v6220 - v6185)
  t520 = (extract<31:0>(v6236) + zext<?>(v6287))
  t521 = (v6293 - v6277)
  t522 = (v6302 + 0x364735)
  t523 = extract<63:56>(v6506)
  t524 = extract<55:48>(v6506)
  t525 = extract<47:40>(v6506)
  t526 = extract<39:32>(v6506)
  t527 = extract<31:24>(v6506)
  t528 = extract<23:16>(v6506)
  t529 = extract<15:8>(v6506)
  t530 = ((v5674 ^ 0x1) | 0x1)
  t531 = zext<?>(v6643)
  t532 = (0x1 & v6644)
  t533 = extract<63:56>(v6680)
  t534 = extract<55:48>(v6680)
  t535 = extract<47:40>(v6680)
  t536 = extract<39:32>(v6680)
  t537 = extract<31:24>(v6680)
  t538 = extract<23:16>(v6680)
  t539 = extract<15:8>(v6680)
  t540 = extract<63:56>(v6746)
  t541 = extract<55:48>(v6746)
  t542 = extract<47:40>(v6746)
  t543 = extract<39:32>(v6746)
  t544 = extract<31:24>(v6746)
  t545 = extract<23:16>(v6746)
  t546 = extract<15:8>(v6746)
  t547 = extract<63:56>(v6847)
  t548 = extract<55:48>(v6847)
  t549 = extract<47:40>(v6847)
  t550 = extract<39:32>(v6847)
  t551 = extract<31:24>(v6847)
  t552 = extract<23:16>(v6847)
  t553 = extract<15:8>(v6847)
  t554 = extract<63:56>(v7027)
  t555 = extract<55:48>(v7027)
  t556 = extract<47:40>(v7027)
  t557 = extract<39:32>(v7027)
  t558 = extract<31:24>(v7027)
  t559 = extract<23:16>(v7027)
  t560 = extract<15:8>(v7027)
  t561 = extract<63:56>(v7378)
  t562 = extract<55:48>(v7378)
  t563 = extract<47:40>(v7378)
  t564 = extract<39:32>(v7378)
  t565 = extract<31:24>(v7378)
  t566 = extract<23:16>(v7378)
  t567 = extract<15:8>(v7378)
  t568 = extract<63:56>(v7883)
  t569 = extract<55:48>(v7883)
  t570 = extract<47:40>(v7883)
  t571 = extract<39:32>(v7883)
  t572 = extract<31:24>(v7883)
  t573 = extract<23:16>(v7883)
  t574 = extract<15:8>(v7883)
  t575 = extract<63:56>(v8783)
  t576 = extract<55:48>(v8783)
  t577 = extract<47:40>(v8783)
  t578 = extract<39:32>(v8783)
  t579 = extract<31:24>(v8783)
  t580 = extract<23:16>(v8783)
  t581 = extract<15:8>(v8783)
  t582 = extract<63:56>(v8811)
  t583 = extract<55:48>(v8811)
  t584 = extract<47:40>(v8811)
  t585 = extract<39:32>(v8811)
  t586 = extract<31:24>(v8811)
  t587 = extract<23:16>(v8811)
  t588 = extract<15:8>(v8811)
  t589 = extract<63:56>(v8824)
  t590 = extract<55:48>(v8824)
  t591 = extract<47:40>(v8824)
  t592 = extract<39:32>(v8824)
  t593 = extract<31:24>(v8824)
  t594 = extract<23:16>(v8824)
  t595 = extract<15:8>(v8824)
  t596 = extract<63:56>(v8837)
  t597 = extract<55:48>(v8837)
  t598 = extract<47:40>(v8837)
  t599 = extract<39:32>(v8837)
  t600 = extract<31:24>(v8837)
  t601 = extract<23:16>(v8837)
  t602 = extract<15:8>(v8837)
  t603 = extract<63:56>(v8850)
  t604 = extract<55:48>(v8850)
  t605 = extract<47:40>(v8850)
  t606 = extract<39:32>(v8850)
  t607 = extract<31:24>(v8850)
  t608 = extract<23:16>(v8850)
  t609 = extract<15:8>(v8850)
  t610 = extract<63:56>(v8863)
  t611 = extract<55:48>(v8863)
  t612 = extract<47:40>(v8863)
  t613 = extract<39:32>(v8863)
  t614 = extract<31:24>(v8863)
  t615 = extract<23:16>(v8863)
  t616 = extract<15:8>(v8863)
  t617 = extract<63:56>(v8796)
  t618 = extract<55:48>(v8796)
  t619 = extract<47:40>(v8796)
  t620 = extract<39:32>(v8796)
  t621 = extract<31:24>(v8796)
  t622 = extract<23:16>(v8796)
  t623 = extract<15:8>(v8796)
  t624 = (extract<31:0>(v9310) & 0x1)
  t625 = extract<63:56>(v9313)
  t626 = extract<55:48>(v9313)
  t627 = extract<47:40>(v9313)
  t628 = extract<39:32>(v9313)
  t629 = extract<31:24>(v9312)
  t630 = extract<23:16>(v9312)
  t631 = extract<15:8>(v9312)
  t632 = extract<63:56>(v9488)
  t633 = extract<55:48>(v9488)
  t634 = extract<47:40>(v9488)
  t635 = extract<39:32>(v9488)
  t636 = extract<31:24>(v9488)
  t637 = extract<23:16>(v9488)
  t638 = extract<15:8>(v9488)
  t639 = extract<63:56>(v9510)
  t640 = extract<55:48>(v9510)
  t641 = extract<47:40>(v9510)
  t642 = extract<39:32>(v9510)
  t643 = extract<31:24>(v9510)
  t644 = extract<23:16>(v9510)
  t645 = extract<15:8>(v9510)
  t646 = extract<63:56>(v9554)
  t647 = extract<55:48>(v9554)
  t648 = extract<47:40>(v9554)
  t649 = extract<39:32>(v9554)
  t650 = extract<31:24>(v9554)
  t651 = extract<23:16>(v9554)
  t652 = extract<15:8>(v9554)
  t653 = extract<63:56>(v9352)
  t654 = extract<55:48>(v9352)
  t655 = extract<47:40>(v9352)
  t656 = extract<39:32>(v9352)
  t657 = extract<31:24>(v9352)
  t658 = extract<23:16>(v9352)
  t659 = extract<15:8>(v9352)
  t660 = extract<63:56>(v9598)
  t661 = extract<55:48>(v9598)
  t662 = extract<47:40>(v9598)
  t663 = extract<39:32>(v9598)
  t664 = extract<31:24>(v9598)
  t665 = extract<23:16>(v9598)
  t666 = extract<15:8>(v9598)
  t667 = extract<63:56>(v9633)
  t668 = extract<55:48>(v9633)
  t669 = extract<47:40>(v9633)
  t670 = extract<39:32>(v9633)
  t671 = extract<31:24>(v9633)
  t672 = extract<23:16>(v9633)
  t673 = extract<15:8>(v9633)
  t674 = extract<63:56>(v9666)
  t675 = extract<55:48>(v9666)
  t676 = extract<47:40>(v9666)
  t677 = extract<39:32>(v9666)
  t678 = extract<31:24>(v9666)
  t679 = extract<23:16>(v9666)
  t680 = extract<15:8>(v9666)
  t681 = extract<63:56>(v9699)
  t682 = extract<55:48>(v9699)
  t683 = extract<47:40>(v9699)
  t684 = extract<39:32>(v9699)
  t685 = extract<31:24>(v9699)
  t686 = extract<23:16>(v9699)
  t687 = extract<15:8>(v9699)
  t688 = extract<63:56>(v9734)
  t689 = extract<55:48>(v9734)
  t690 = extract<47:40>(v9734)
  t691 = extract<39:32>(v9734)
  t692 = extract<31:24>(v9734)
  t693 = extract<23:16>(v9734)
  t694 = extract<15:8>(v9734)
  t695 = extract<63:56>(v9820)
  t696 = extract<55:48>(v9820)
  t697 = extract<47:40>(v9820)
  t698 = extract<39:32>(v9820)
  t699 = extract<31:24>(v9820)
  t700 = extract<23:16>(v9820)
  t701 = extract<15:8>(v9820)
  t702 = concat(v9743, v9744, v9745, v9746, v9747, v9748, v9749, v9750, v9708, v9709, v9710, v9711, v9712, v9713, v9714, v9715)
  t703 = concat(v7193, v7194, v7195, v7196, v7197, v7198, v7199, v7200, v9675, v9676, v9677, v9678, v9679, v9680, v9681, v9682)
  t704 = concat(v7001, v7002, v7003, v7004, v7005, v7006, v7007, v7008, v9642, v9643, v9644, v9645, v9646, v9647, v9648, v9649)
  t705 = concat(v9607, v9608, v9609, v9610, v9611, v9612, v9613, v9614, v6821, v6822, v6823, v6824, v6825, v6826, v6827, v6828)
  t706 = concat(v2450, v2451, v2452, v2453, v2454, v2455, v2456, v2457, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t707 = concat(v9574, v9575, v9576, v9577, v9578, v9579, v9580, v9581, v2214, v2215, v2216, v2217, v2218, v2219, v2220, v2221)
  t708 = concat(v2184, v2185, v2186, v2187, v2188, v2189, v2190, v2191, v9563, v9564, v9565, v9566, v9567, v9568, v9569, v9570)
  t709 = concat(v9530, v9531, v9532, v9533, v9534, v9535, v9536, v9537, v2135, v2136, v2137, v2138, v2139, v2140, v2141, v2142)
  t710 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v2124, v2125, v2126, v2127, v2128, v2129, v2130, v2131)
  t711 = concat(v6603, v6604, v6605, v6606, v6607, v6608, v6609, v6610, v9519, v9520, v9521, v9522, v9523, v9524, v9525, v9526)
  t712 = extract<63:56>(v10723)
  t713 = extract<55:48>(v10723)
  t714 = extract<47:40>(v10723)
  t715 = extract<39:32>(v10723)
  t716 = extract<31:24>(v10723)
  t717 = extract<23:16>(v10723)
  t718 = extract<15:8>(v10723)
  t719 = extract<63:56>(v10744)
  t720 = extract<55:48>(v10744)
  t721 = extract<47:40>(v10744)
  t722 = extract<39:32>(v10744)
  t723 = extract<31:24>(v10744)
  t724 = extract<23:16>(v10744)
  t725 = extract<15:8>(v10744)
  t726 = extract<63:56>(v9879)
  t727 = extract<55:48>(v9879)
  t728 = extract<47:40>(v9879)
  t729 = extract<39:32>(v9879)
  t730 = extract<31:24>(v9879)
  t731 = extract<23:16>(v9879)
  t732 = extract<15:8>(v9879)
  t733 = (v10807 - v10809)
  t734 = extract<63:56>(v10807)
  t735 = extract<55:48>(v10807)
  t736 = extract<47:40>(v10807)
  t737 = extract<39:32>(v10807)
  t738 = extract<31:24>(v10807)
  t739 = extract<23:16>(v10807)
  t740 = extract<15:8>(v10807)
  t741 = extract<63:56>(v10887)
  t742 = extract<55:48>(v10887)
  t743 = extract<47:40>(v10887)
  t744 = extract<39:32>(v10887)
  t745 = extract<31:24>(v10887)
  t746 = extract<23:16>(v10887)
  t747 = extract<15:8>(v10887)
  t748 = extract<63:56>(v10925)
  t749 = extract<55:48>(v10925)
  t750 = extract<47:40>(v10925)
  t751 = extract<39:32>(v10925)
  t752 = extract<31:24>(v10925)
  t753 = extract<23:16>(v10925)
  t754 = extract<15:8>(v10925)
  t755 = extract<63:56>(v10963)
  t756 = extract<55:48>(v10963)
  t757 = extract<47:40>(v10963)
  t758 = extract<39:32>(v10963)
  t759 = extract<31:24>(v10963)
  t760 = extract<23:16>(v10963)
  t761 = extract<15:8>(v10963)
  t762 = extract<63:56>(v11028)
  t763 = extract<55:48>(v11028)
  t764 = extract<47:40>(v11028)
  t765 = extract<39:32>(v11028)
  t766 = extract<31:24>(v11028)
  t767 = extract<23:16>(v11028)
  t768 = extract<15:8>(v11028)
  t769 = extract<63:56>(v11066)
  t770 = extract<55:48>(v11066)
  t771 = extract<47:40>(v11066)
  t772 = extract<39:32>(v11066)
  t773 = extract<31:24>(v11066)
  t774 = extract<23:16>(v11066)
  t775 = extract<15:8>(v11066)
  t776 = extract<63:56>(v11104)
  t777 = extract<55:48>(v11104)
  t778 = extract<47:40>(v11104)
  t779 = extract<39:32>(v11104)
  t780 = extract<31:24>(v11104)
  t781 = extract<23:16>(v11104)
  t782 = extract<15:8>(v11104)
  t783 = extract<63:56>(v11142)
  t784 = extract<55:48>(v11142)
  t785 = extract<47:40>(v11142)
  t786 = extract<39:32>(v11142)
  t787 = extract<31:24>(v11142)
  t788 = extract<23:16>(v11142)
  t789 = extract<15:8>(v11142)
  t790 = extract<63:56>(v11477)
  t791 = extract<55:48>(v11477)
  t792 = extract<47:40>(v11477)
  t793 = extract<39:32>(v11477)
  t794 = extract<31:24>(v11477)
  t795 = extract<23:16>(v11477)
  t796 = extract<15:8>(v11477)
  t797 = extract<63:56>(v11494)
  t798 = extract<55:48>(v11494)
  t799 = extract<47:40>(v11494)
  t800 = extract<39:32>(v11494)
  t801 = extract<31:24>(v11494)
  t802 = extract<23:16>(v11494)
  t803 = extract<15:8>(v11494)
  t804 = extract<63:56>(v11509)
  t805 = extract<55:48>(v11509)
  t806 = extract<47:40>(v11509)
  t807 = extract<39:32>(v11509)
  t808 = extract<31:24>(v11509)
  t809 = extract<23:16>(v11509)
  t810 = extract<15:8>(v11509)
  t811 = extract<63:56>(v11532)
  t812 = extract<55:48>(v11532)
  t813 = extract<47:40>(v11532)
  t814 = extract<39:32>(v11532)
  t815 = extract<31:24>(v11532)
  t816 = extract<23:16>(v11532)
  t817 = extract<15:8>(v11532)
  t818 = extract<63:56>(v11549)
  t819 = extract<55:48>(v11549)
  t820 = extract<47:40>(v11549)
  t821 = extract<39:32>(v11549)
  t822 = extract<31:24>(v11549)
  t823 = extract<23:16>(v11549)
  t824 = extract<15:8>(v11549)
  t825 = extract<63:56>(v11566)
  t826 = extract<55:48>(v11566)
  t827 = extract<47:40>(v11566)
  t828 = extract<39:32>(v11566)
  t829 = extract<31:24>(v11566)
  t830 = extract<23:16>(v11566)
  t831 = extract<15:8>(v11566)
  t832 = extract<63:56>(v11581)
  t833 = extract<55:48>(v11581)
  t834 = extract<47:40>(v11581)
  t835 = extract<39:32>(v11581)
  t836 = extract<31:24>(v11581)
  t837 = extract<23:16>(v11581)
  t838 = extract<15:8>(v11581)
  t839 = extract<63:56>(v11652)
  t840 = extract<55:48>(v11652)
  t841 = extract<47:40>(v11652)
  t842 = extract<39:32>(v11652)
  t843 = extract<31:24>(v11652)
  t844 = extract<23:16>(v11652)
  t845 = extract<15:8>(v11652)
  t846 = extract<63:56>(v11665)
  t847 = extract<55:48>(v11665)
  t848 = extract<47:40>(v11665)
  t849 = extract<39:32>(v11665)
  t850 = extract<31:24>(v11665)
  t851 = extract<23:16>(v11665)
  t852 = extract<15:8>(v11665)
  t853 = extract<63:56>(v11678)
  t854 = extract<55:48>(v11678)
  t855 = extract<47:40>(v11678)
  t856 = extract<39:32>(v11678)
  t857 = extract<31:24>(v11678)
  t858 = extract<23:16>(v11678)
  t859 = extract<15:8>(v11678)
  t860 = extract<63:56>(v11706)
  t861 = extract<55:48>(v11706)
  t862 = extract<47:40>(v11706)
  t863 = extract<39:32>(v11706)
  t864 = extract<31:24>(v11706)
  t865 = extract<23:16>(v11706)
  t866 = extract<15:8>(v11706)
  t867 = extract<63:56>(v11719)
  t868 = extract<55:48>(v11719)
  t869 = extract<47:40>(v11719)
  t870 = extract<39:32>(v11719)
  t871 = extract<31:24>(v11719)
  t872 = extract<23:16>(v11719)
  t873 = extract<15:8>(v11719)
  t874 = extract<63:56>(v11732)
  t875 = extract<55:48>(v11732)
  t876 = extract<47:40>(v11732)
  t877 = extract<39:32>(v11732)
  t878 = extract<31:24>(v11732)
  t879 = extract<23:16>(v11732)
  t880 = extract<15:8>(v11732)
  t881 = extract<63:56>(v11745)
  t882 = extract<55:48>(v11745)
  t883 = extract<47:40>(v11745)
  t884 = extract<39:32>(v11745)
  t885 = extract<31:24>(v11745)
  t886 = extract<23:16>(v11745)
  t887 = extract<15:8>(v11745)
  t888 = extract<63:56>(v11758)
  t889 = extract<55:48>(v11758)
  t890 = extract<47:40>(v11758)
  t891 = extract<39:32>(v11758)
  t892 = extract<31:24>(v11758)
  t893 = extract<23:16>(v11758)
  t894 = extract<15:8>(v11758)
  t895 = extract<63:56>(v11773)
  t896 = extract<55:48>(v11773)
  t897 = extract<47:40>(v11773)
  t898 = extract<39:32>(v11773)
  t899 = extract<31:24>(v11773)
  t900 = extract<23:16>(v11773)
  t901 = extract<15:8>(v11773)
  t902 = extract<63:56>(v11691)
  t903 = extract<55:48>(v11691)
  t904 = extract<47:40>(v11691)
  t905 = extract<39:32>(v11691)
  t906 = extract<31:24>(v11691)
  t907 = extract<23:16>(v11691)
  t908 = extract<15:8>(v11691)
  t909 = extract<31:0>(v12104)
  t910 = ((((~(v10820) & ~(v10824)) == 1) ? 0x1 : 0x0) & v10845)
  t911 = zext<?>(v12126)
  t912 = extract<63:56>(v12130)
  t913 = extract<55:48>(v12130)
  t914 = extract<47:40>(v12130)
  t915 = extract<39:32>(v12130)
  t916 = extract<31:24>(v12130)
  t917 = extract<23:16>(v12130)
  t918 = extract<15:8>(v12130)
  t919 = extract<63:56>(v12164)
  t920 = extract<55:48>(v12164)
  t921 = extract<47:40>(v12164)
  t922 = extract<39:32>(v12164)
  t923 = extract<31:24>(v12164)
  t924 = extract<23:16>(v12164)
  t925 = extract<15:8>(v12164)
  t926 = extract<63:56>(v12193)
  t927 = extract<55:48>(v12193)
  t928 = extract<47:40>(v12193)
  t929 = extract<39:32>(v12193)
  t930 = extract<31:24>(v12193)
  t931 = extract<23:16>(v12193)
  t932 = extract<15:8>(v12193)
  t933 = (extract<31:0>(v12208) & extract<31:0>(v12104))
  t934 = extract<63:56>(v12211)
  t935 = extract<55:48>(v12211)
  t936 = extract<47:40>(v12211)
  t937 = extract<39:32>(v12211)
  t938 = extract<31:24>(v12210)
  t939 = extract<23:16>(v12210)
  t940 = extract<15:8>(v12210)
  t941 = extract<63:56>(v12386)
  t942 = extract<55:48>(v12386)
  t943 = extract<47:40>(v12386)
  t944 = extract<39:32>(v12386)
  t945 = extract<31:24>(v12386)
  t946 = extract<23:16>(v12386)
  t947 = extract<15:8>(v12386)
  t948 = extract<63:56>(v12408)
  t949 = extract<55:48>(v12408)
  t950 = extract<47:40>(v12408)
  t951 = extract<39:32>(v12408)
  t952 = extract<31:24>(v12408)
  t953 = extract<23:16>(v12408)
  t954 = extract<15:8>(v12408)
  t955 = extract<63:56>(v12452)
  t956 = extract<55:48>(v12452)
  t957 = extract<47:40>(v12452)
  t958 = extract<39:32>(v12452)
  t959 = extract<31:24>(v12452)
  t960 = extract<23:16>(v12452)
  t961 = extract<15:8>(v12452)
  t962 = extract<63:56>(v12250)
  t963 = extract<55:48>(v12250)
  t964 = extract<47:40>(v12250)
  t965 = extract<39:32>(v12250)
  t966 = extract<31:24>(v12250)
  t967 = extract<23:16>(v12250)
  t968 = extract<15:8>(v12250)
  t969 = extract<63:56>(v12496)
  t970 = extract<55:48>(v12496)
  t971 = extract<47:40>(v12496)
  t972 = extract<39:32>(v12496)
  t973 = extract<31:24>(v12496)
  t974 = extract<23:16>(v12496)
  t975 = extract<15:8>(v12496)
  t976 = extract<63:56>(v12531)
  t977 = extract<55:48>(v12531)
  t978 = extract<47:40>(v12531)
  t979 = extract<39:32>(v12531)
  t980 = extract<31:24>(v12531)
  t981 = extract<23:16>(v12531)
  t982 = extract<15:8>(v12531)
  t983 = extract<63:56>(v12564)
  t984 = extract<55:48>(v12564)
  t985 = extract<47:40>(v12564)
  t986 = extract<39:32>(v12564)
  t987 = extract<31:24>(v12564)
  t988 = extract<23:16>(v12564)
  t989 = extract<15:8>(v12564)
  t990 = extract<63:56>(v12597)
  t991 = extract<55:48>(v12597)
  t992 = extract<47:40>(v12597)
  t993 = extract<39:32>(v12597)
  t994 = extract<31:24>(v12597)
  t995 = extract<23:16>(v12597)
  t996 = extract<15:8>(v12597)
  t997 = extract<63:56>(v12632)
  t998 = extract<55:48>(v12632)
  t999 = extract<47:40>(v12632)
  t1000 = extract<39:32>(v12632)
  t1001 = extract<31:24>(v12632)
  t1002 = extract<23:16>(v12632)
  t1003 = extract<15:8>(v12632)
  t1004 = extract<63:56>(v12651)
  t1005 = extract<55:48>(v12651)
  t1006 = extract<47:40>(v12651)
  t1007 = extract<39:32>(v12651)
  t1008 = extract<31:24>(v12651)
  t1009 = extract<23:16>(v12651)
  t1010 = extract<15:8>(v12651)
  t1011 = extract<63:56>(v12675)
  t1012 = extract<55:48>(v12675)
  t1013 = extract<47:40>(v12675)
  t1014 = extract<39:32>(v12675)
  t1015 = extract<31:24>(v12675)
  t1016 = extract<23:16>(v12675)
  t1017 = extract<15:8>(v12675)
  t1018 = extract<63:56>(v12718)
  t1019 = extract<55:48>(v12718)
  t1020 = extract<47:40>(v12718)
  t1021 = extract<39:32>(v12718)
  t1022 = extract<31:24>(v12718)
  t1023 = extract<23:16>(v12718)
  t1024 = extract<15:8>(v12718)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142346642: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141a83489: mov rbp, rsp
    rbp = v2770;

    // 0x141a83493: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141a8349e: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141a834ac: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x141a834b4: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x141a834f1: mov rax, rdi
    rax = v2875;

    // 0x141a83502: mov rdx, rdi
    rdx = v2892;

    // 0x141a83515: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x141a83528: add rcx, r8
    rcx = v2937;

    // 0x141a8352b: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x141a8353a: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x141a83549: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141a83555: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x141a83570: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x141a8358e: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x141a8359a: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x141a835c1: mov r9, rcx
    r9 = v3072;

    // 0x141a835c4: mov r10, rcx
    r10 = v3072;

    // 0x141a835c7: xor r9, r8
    r9 = v3074;

    // 0x141a835ce: mov rcx, r9
    rcx = v3087;

    // 0x141a835d5: mov rdx, r9
    rdx = v3087;

    // 0x141a835f0: mov r9, r10
    r9 = v3078;

    // 0x141a835f3: mov rbx, r10
    rbx = v3078;

    // 0x141a835f6: xor r9, r8
    r9 = v3127;

    // 0x141a835fd: mov rcx, r9
    rcx = v3140;

    // 0x141a83604: mov r10, r9
    r10 = v3140;

    // 0x141a8362f: mov r9, rbx
    r9 = v3131;

    // 0x141a83632: mov r15, rbx
    r15 = v3131;

    // 0x141a83635: xor r9, r8
    r9 = v3196;

    // 0x141a8363c: mov rcx, r9
    rcx = v3209;

    // 0x141a83643: mov r10, r9
    r10 = v3209;

    // 0x141a8368d: or rcx, r11
    rcx = v3189;

    // 0x141a8369d: mov r14, r15
    r14 = v3200;

    // 0x141a836a0: mov r8, r15
    r8 = v3200;

    // 0x141a836aa: xor r14, r11
    r14 = v3318;

    // 0x141a836b1: mov rcx, r14
    rcx = v3342;

    // 0x141a836b8: mov r15, r14
    r15 = v3342;

    // 0x141a836e9: imul r10, rcx
    r10 = v3294;

    // 0x141a836ed: mov r11, rcx
    r11 = v3403;

    // 0x141a836ff: add rax, r9
    rax = v3451;

    // 0x141a83710: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2822;

    // 0x141a83742: mov r14, rsi
    r14 = v3539;

    // 0x141a8374f: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2979;

    // 0x141a83753: mov rsi, rcx
    rsi = v3545;

    // 0x141a8376a: mov rdi, rcx
    rdi = v3545;

    // 0x141a8376d: mov rbx, rcx
    rbx = v3545;

    // 0x141a8377e: mov r15, r9
    r15 = v3569;

    // 0x141a83794: xor r8, rdi
    r8 = v3625;

    // 0x141a8379b: mov rcx, r8
    rcx = v3634;

    // 0x141a837a2: mov r10, r8
    r10 = v3634;

    // 0x141a837b6: add r15, rsi
    r15 = v3665;

    // 0x141a837ca: mov r9, r13
    r9 = v2818;

    // 0x141a837d4: mov rcx, r9
    rcx = v3703;

    // 0x141a837db: mov rsi, r9
    rsi = v3703;

    // 0x141a837e8: mov r8, r10
    r8 = v3732;

    // 0x141a83803: mov r9, r13
    r9 = v2818;

    // 0x141a8380d: mov rcx, r9
    rcx = v3774;

    // 0x141a83814: mov rdx, r9
    rdx = v3774;

    // 0x141a8383f: mov rdi, r13
    rdi = v2818;

    // 0x141a83849: mov rcx, rdi
    rcx = v3841;

    // 0x141a83850: mov r10, rdi
    r10 = v3841;

    // 0x141a8388a: imul rsi, r11
    rsi = v3925;

    // 0x141a838a1: mov r10, r13
    r10 = v2818;

    // 0x141a838ab: mov rcx, r10
    rcx = v3964;

    // 0x141a838b2: mov r11, r10
    r11 = v3964;

    // 0x141a838dd: mov r8, rcx
    r8 = v4025;

    // 0x141a838f5: mov rcx, r13
    rcx = v4054;

    // 0x141a838fc: mov r9, r13
    r9 = v4054;

    // 0x141a83917: mov rax, r9
    rax = v4094;

    // 0x141a83935: add r12, rsi
    r12 = v3933;

    // 0x141a83942: mov rsi, rbx
    rsi = v3578;

    // 0x141a83945: xor rsi, rdx
    rsi = v4155;

    // 0x141a8394c: mov rcx, rsi
    rcx = v4166;

    // 0x141a83953: mov rax, rsi
    rax = v4166;

    // 0x141a83967: mov r9, rbx
    r9 = v3578;

    // 0x141a8396a: xor r9, rdi
    r9 = v4195;

    // 0x141a83971: mov rcx, r9
    rcx = v4206;

    // 0x141a83978: mov r10, r9
    r10 = v4206;

    // 0x141a839a0: mov r10, rcx
    r10 = v4266;

    // 0x141a839b1: mov r9, rbx
    r9 = v3578;

    // 0x141a839b4: mov rsi, rbx
    rsi = v3578;

    // 0x141a839b7: xor rsi, rdx
    rsi = v4286;

    // 0x141a839be: mov rcx, rsi
    rcx = v4299;

    // 0x141a839c5: mov rdi, rsi
    rdi = v4299;

    // 0x141a839ed: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2822;

    // 0x141a839f3: mov r8, qword ptr [rbp - 0x10]
    r8 = v2875;

    // 0x141a83a0f: mov r11, rsi
    r11 = v4400;

    // 0x141a83a12: mov rcx, r10
    rcx = v4273;

    // 0x141a83a25: mov rdi, r9
    rdi = v4288;

    // 0x141a83a28: mov r10, r9
    r10 = v4288;

    // 0x141a83a2b: xor rdi, rsi
    rdi = v4417;

    // 0x141a83a32: mov rcx, rdi
    rcx = v4430;

    // 0x141a83a39: mov r9, rdi
    r9 = v4430;

    // 0x141a83a73: mov rdi, rdx
    rdi = v4512;

    // 0x141a83a84: mov rsi, r10
    rsi = v4421;

    // 0x141a83a87: xor rsi, rdx
    rsi = v4532;

    // 0x141a83a8e: mov rcx, rsi
    rcx = v4543;

    // 0x141a83a95: mov r8, rsi
    r8 = v4543;

    // 0x141a83ab0: mov rax, r8
    rax = v4583;

    // 0x141a83abd: sub rax, r11
    rax = v4603;

    // 0x141a83ae3: add rax, r12
    rax = v4147;

    // 0x141a83b04: mov rcx, rbx
    rcx = v4366;

    // 0x141a83b26: mov r8, rbx
    r8 = v4366;

    // 0x141a83b29: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3044;

    // 0x141a83b2d: imul r10, rdi
    r10 = t1;

    // 0x141a83b31: mov r15, r10
    r15 = v4748;

    // 0x141a83b34: shr r15, 0x38
    r15 = t2;

    // 0x141a83b42: imul r14, qword ptr [rbp - 0x18]
    r14 = t3;

    // 0x141a83b47: mov rdx, r10
    rdx = v4748;

    // 0x141a83b4a: shr rdx, 0x1c
    rdx = t4;

    // 0x141a83b53: mov eax, edx
    rax = t5;

    // 0x141a83b55: and eax, ebx
    rax = t6;

    // 0x141a83b57: mov r9d, r10d
    r9 = t7;

    // 0x141a83b5a: and r9d, ebx
    r9 = t8;

    // 0x141a83b5d: mov r11d, r14d
    r11 = t9;

    // 0x141a83b60: shr r11d, 0x1c
    r11 = t10;

    // 0x141a83b64: lea esi, [r10 + r14]
    rsi = t11;

    // 0x141a83b68: and esi, ebx
    rsi = t12;

    // 0x141a83b6f: seta cl
    rcx = t13;

    // 0x141a83b72: add r11d, ecx
    r11 = t14;

    // 0x141a83b75: add edx, r11d
    rdx = t15;

    // 0x141a83b78: mov r9d, edx
    r9 = t15;

    // 0x141a83b7b: and r9d, ebx
    r9 = t16;

    // 0x141a83b81: seta al
    rax = t17;

    // 0x141a83b87: sete r11b
    r11 = t18;

    // 0x141a83b8b: and cl, r11b
    rcx = t19;

    // 0x141a83b8e: or cl, al
    rcx = t20;

    // 0x141a83b90: add cl, r15b
    rcx = t21;

    // 0x141a83b93: add r10d, r14d
    r10 = t22;

    // 0x141a83b96: dec r10d
    r10 = t23;

    // 0x141a83b99: and r10d, ebx
    r10 = t24;

    // 0x141a83ba1: seta al
    rax = t25;

    // 0x141a83ba4: lea r10d, [rax + rdx]
    r10 = t26;

    // 0x141a83ba8: dec r10d
    r10 = t27;

    // 0x141a83bab: and r10d, ebx
    r10 = t28;

    // 0x141a83bb1: seta bl
    rbx = t29;

    // 0x141a83bd5: or al, bl
    rax = t30;

    // 0x141a83bd7: add al, cl
    rax = t31;

    // 0x141a83bd9: dec al
    rax = t32;

    // 0x141a83bdb: shr al, 7
    rax = t33;

    // 0x141a83bde: lea r10, [r8 + rdi]
    r10 = t34;

    // 0x141a83be2: shr r10, 0x3f
    r10 = t35;

    // 0x141a83be6: mov r15d, r10d
    r15 = t36;

    // 0x141a83be9: and r15b, al
    r15 = t37;

    // 0x141a83bec: xor r15b, al
    r15 = t38;

    // 0x141a83bef: shl rdx, 0x1c
    rdx = t39;

    // 0x141a83bf3: or rsi, rdx
    rsi = t40;

    // 0x141a83c00: and r13, rsi
    r13 = t41;

    // 0x141a83c03: movzx ecx, cl
    rcx = t42;

    // 0x141a83c06: shl rcx, 0x38
    rcx = t43;

    // 0x141a83c0a: or r13, rcx
    r13 = t44;

    // 0x141a83c17: mov rbx, r13
    rbx = v5098;

    // 0x141a83c1a: xor rbx, r11
    rbx = t45;

    // 0x141a83c1d: imul rbx, r11
    rbx = t46;

    // 0x141a83c21: mov rcx, rbx
    rcx = v5116;

    // 0x141a83c24: shr rcx, 0x3c
    rcx = t47;

    // 0x141a83c28: mov rsi, rbx
    rsi = v5116;

    // 0x141a83c2b: shr rsi, 0x20
    rsi = t48;

    // 0x141a83c2f: shr rsi, cl
    rsi = t49;

    // 0x141a83c3c: mov rax, r13
    rax = v5098;

    // 0x141a83c3f: xor rax, rdi
    rax = t50;

    // 0x141a83c42: imul rax, rdi
    rax = t51;

    // 0x141a83c46: mov rcx, rax
    rcx = v5156;

    // 0x141a83c49: shr rcx, 0x3c
    rcx = t52;

    // 0x141a83c4d: mov rdx, rax
    rdx = v5156;

    // 0x141a83c50: shr rdx, 0x20
    rdx = t53;

    // 0x141a83c54: shr rdx, cl
    rdx = t54;

    // 0x141a83c57: xor rsi, rbx
    rsi = t55;

    // 0x141a83c5a: imul rsi, r11
    rsi = t56;

    // 0x141a83c5e: xor rdx, rax
    rdx = t57;

    // 0x141a83c61: imul rdx, rdi
    rdx = t58;

    // 0x141a83c65: xor rsi, rdx
    rsi = t59;

    // 0x141a83c72: xor rax, rsi
    rax = t60;

    // 0x141a83c7f: mov rdi, r13
    rdi = v5098;

    // 0x141a83c82: xor rdi, rsi
    rdi = t61;

    // 0x141a83c85: imul rdi, rsi
    rdi = t62;

    // 0x141a83c89: mov rcx, rdi
    rcx = v5234;

    // 0x141a83c8c: shr rcx, 0x3c
    rcx = t63;

    // 0x141a83c90: mov r11, rdi
    r11 = v5234;

    // 0x141a83c93: shr r11, 0x20
    r11 = t64;

    // 0x141a83c97: shr r11, cl
    r11 = t65;

    // 0x141a83c9a: xor r11, rdi
    r11 = t66;

    // 0x141a83c9d: imul r11, rsi
    r11 = t67;

    // 0x141a83ca1: xor r11, rdx
    r11 = t68;

    // 0x141a83cae: xor rsi, r11
    rsi = t69;

    // 0x141a83cb1: or rsi, rax
    rsi = t70;

    // 0x141a83cbe: xor r13, rax
    r13 = t71;

    // 0x141a83cc1: imul r13, rax
    r13 = t72;

    // 0x141a83cc5: mov rcx, r13
    rcx = v5306;

    // 0x141a83cc8: shr rcx, 0x3c
    rcx = t73;

    // 0x141a83ccc: mov rdi, r13
    rdi = v5306;

    // 0x141a83ccf: shr rdi, 0x20
    rdi = t74;

    // 0x141a83cd3: shr rdi, cl
    rdi = t75;

    // 0x141a83cd6: xor rdi, r13
    rdi = t76;

    // 0x141a83cd9: imul rdi, rax
    rdi = t77;

    // 0x141a83cdd: xor rdi, rdx
    rdi = t78;

    // 0x141a83cea: xor rax, rdi
    rax = t79;

    // 0x141a83ced: or rax, rsi
    rax = t80;

    // 0x141a83cf0: setne bl
    rbx = t81;

    // 0x141a83cfd: mov r8, qword ptr [rbp - 0x70]
    r8 = v3005;

    // 0x141a83d01: mov rsi, r8
    rsi = v5373;

    // 0x141a83d04: xor rsi, rdx
    rsi = v5371;

    // 0x141a83d0b: mov rcx, rsi
    rcx = v5384;

    // 0x141a83d12: mov rax, rsi
    rax = v5384;

    // 0x141a83d26: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3463;

    // 0x141a83d2a: mov r9, qword ptr [rbp - 0x38]
    r9 = v3503;

    // 0x141a83d43: mov rdi, r8
    rdi = v5373;

    // 0x141a83d46: mov r9, r8
    r9 = v5373;

    // 0x141a83d49: xor rdi, rdx
    rdi = v5441;

    // 0x141a83d50: mov rcx, rdi
    rcx = v5454;

    // 0x141a83d57: mov rsi, rdi
    rsi = v5454;

    // 0x141a83d82: mov rdi, r9
    rdi = v5445;

    // 0x141a83d85: mov rdx, r9
    rdx = v5445;

    // 0x141a83d88: xor rdi, r11
    rdi = v5510;

    // 0x141a83d8f: mov rcx, rdi
    rcx = v5523;

    // 0x141a83d96: mov rax, rdi
    rax = v5523;

    // 0x141a83daa: xor rdx, r9
    rdx = v5552;

    // 0x141a83db1: mov rcx, rdx
    rcx = v5561;

    // 0x141a83db8: mov r13, rdx
    r13 = v5561;

    // 0x141a83df3: not r15b
    r15 = t82;

    // 0x141a83df6: and bl, r15b
    rbx = t83;

    // 0x141a83df9: and r10b, bl
    r10 = t84;

    // 0x141a83dff: movzx eax, r10b
    rax = t85;

    // 0x141a83e03: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2875;

    // 0x141a83e15: or rsi, rdi
    rsi = v5698;

    // 0x141a83e1c: mov r10, qword ptr [rbp - 0xa0]
    r10 = v4678;

    // 0x141a83e31: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3897;

    // 0x141a83e47: mov rdi, r9
    rdi = v5746;

    // 0x141a83e4a: xor rdi, rsi
    rdi = v5750;

    // 0x141a83e51: mov rcx, rdi
    rcx = v5761;

    // 0x141a83e58: mov rdx, rdi
    rdx = v5761;

    // 0x141a83e73: mov rdi, r9
    rdi = v5746;

    // 0x141a83e76: xor rdi, rsi
    rdi = v5801;

    // 0x141a83e7d: mov rcx, rdi
    rcx = v5812;

    // 0x141a83e84: mov rbx, rdi
    rbx = v5812;

    // 0x141a83ea2: mov rdi, r9
    rdi = v5746;

    // 0x141a83ea5: xor rdi, rsi
    rdi = v5859;

    // 0x141a83eac: mov rcx, rdi
    rcx = v5870;

    // 0x141a83eb3: mov r11, rdi
    r11 = v5870;

    // 0x141a83ee1: or rdx, rcx
    rdx = v5901;

    // 0x141a83eee: mov rdi, r9
    rdi = v5746;

    // 0x141a83ef1: xor rdi, rsi
    rdi = v5942;

    // 0x141a83ef8: mov rcx, rdi
    rcx = v5953;

    // 0x141a83eff: mov r11, rdi
    r11 = v5953;

    // 0x141a83f20: or rcx, rdx
    rcx = v5935;

    // 0x141a83f33: mov rdi, r9
    rdi = v5746;

    // 0x141a83f36: xor rdi, rsi
    rdi = v6025;

    // 0x141a83f3d: mov rcx, rdi
    rcx = v6036;

    // 0x141a83f44: mov r8, rdi
    r8 = v6036;

    // 0x141a83f54: mov r13, rcx
    r13 = v6067;

    // 0x141a83f65: mov rdx, r8
    rdx = v6087;

    // 0x141a83f6b: sub rdx, qword ptr [rbp - 0xa8]
    rdx = v6107;

    // 0x141a83f72: sub rdx, qword ptr [rbp - 0xb0]
    rdx = v6115;

    // 0x141a83f79: sub rdx, r10
    rdx = v6123;

    // 0x141a83f90: add r12, qword ptr [rbp - 0xb8]
    r12 = v6149;

    // 0x141a83f97: add r12, r10
    r12 = v6157;

    // 0x141a83f9e: add r12, rsi
    r12 = v6165;

    // 0x141a83fab: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v2953;

    // 0x141a83fb2: mov rdi, rcx
    rdi = v6187;

    // 0x141a83fb5: and rdi, rsi
    rdi = t86;

    // 0x141a83fb8: add rdi, rdi
    rdi = t87;

    // 0x141a83fbb: lea rdx, [rcx + rsi]
    rdx = t88;

    // 0x141a83fbf: mov r11, rdx
    r11 = v6206;

    // 0x141a83fc2: sub rdx, rdi
    rdx = t89;

    // 0x141a83fcf: and r11, rdi
    r11 = t90;

    // 0x141a83fd2: and rdx, rdi
    rdx = t91;

    // 0x141a83fd5: mov rbx, rcx
    rbx = v6187;

    // 0x141a83fd8: shr rbx, 0x29
    rbx = t92;

    // 0x141a83fdc: mov rdi, rcx
    rdi = v6187;

    // 0x141a83fdf: shr rdi, 0x28
    rdi = t93;

    // 0x141a83fe3: and edi, 0x6c8e6a
    rdi = t94;

    // 0x141a83fef: seta r15b
    r15 = t95;

    // 0x141a83ff3: or r15d, edi
    r15 = t96;

    // 0x141a83ff9: adc ebx, 0
    rbx = t97;

    // 0x141a83ffc: sub ebx, r15d
    rbx = t98;

    // 0x141a83fff: add ebx, 0x364735
    rbx = t99;

    // 0x141a84005: shl rbx, 0x29
    rbx = t100;

    // 0x141a84009: or rbx, rdx
    rbx = t101;

    // 0x141a8401a: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3403;

    // 0x141a8401e: mov r10, qword ptr [rbp - 0x68]
    r10 = v4025;

    // 0x141a84022: or rdi, r10
    rdi = v6340;

    // 0x141a8402f: mov r9, qword ptr [rbp - 0x18]
    r9 = v2805;

    // 0x141a84033: imul rsi, r9
    rsi = t102;

    // 0x141a84037: sub r9, rbx
    r9 = t103;

    // 0x141a8403a: imul rdi, r9
    rdi = v6359;

    // 0x141a8403e: mov r11, qword ptr [rbp - 0x78]
    r11 = v4512;

    // 0x141a84042: or r11, qword ptr [rbp - 0x80]
    r11 = v4372;

    // 0x141a84046: lea r15, [rbx + rdi]
    r15 = t104;

    // 0x141a8404a: sub r14, r15
    r14 = t105;

    // 0x141a84051: add rdi, r14
    rdi = v6367;

    // 0x141a84054: sub r9, rdi
    r9 = t106;

    // 0x141a84057: sub rsi, r15
    rsi = t107;

    // 0x141a8405a: sub rsi, r14
    rsi = v6410;

    // 0x141a8405d: sub rdx, r15
    rdx = t108;

    // 0x141a84060: sub rdx, r14
    rdx = v6426;

    // 0x141a84063: add r14, r15
    r14 = v6380;

    // 0x141a8406b: sub rdx, rsi
    rdx = v6434;

    // 0x141a8406e: sub r9, rsi
    r9 = v6402;

    // 0x141a84071: add r14, rsi
    r14 = v6442;

    // 0x141a84074: mov rdi, qword ptr [rbp - 0x38]
    rdi = v5698;

    // 0x141a8407c: sub r9, rdx
    r9 = v6462;

    // 0x141a8407f: add r14, rdx
    r14 = v6470;

    // 0x141a84082: mov r8, r13
    r8 = v6074;

    // 0x141a84089: add r14, r9
    r14 = v6492;

    // 0x141a8408c: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v4488;

    // 0x141a84097: mov r9, r13
    r9 = v6074;

    // 0x141a8409e: or r9, rdi
    r9 = v6478;

    // 0x141a840a5: mov r13, rdi
    r13 = v6478;

    // 0x141a840a8: mov r15b, byte ptr [rbp - 3]
    r15 = t109;

    // 0x141a840d0: mov r12, qword ptr [rbp - 0xd8]
    r12 = v2673;

    // 0x141a840ea: xor al, 1
    rax = t110;

    // 0x141a840ec: or al, r15b
    rax = t111;

    // 0x141a840ef: movzx r14d, al
    r14 = t112;

    // 0x141a840f7: and eax, r14d
    rax = t113;

    // 0x141a840fa: or rax, r9
    rax = v6650;

    // 0x141a84107: imul rdi, rax
    rdi = t114;

    // 0x141a84115: add r14, rdi
    r14 = t115;

    // 0x141a84118: imul r14, qword ptr [rbp - 0x108]
    r14 = t116;

    // 0x141a84125: sub rcx, rbx
    rcx = t117;

    // 0x141a84128: mov rdi, r10
    rdi = v6342;

    // 0x141a8412b: or rdi, r13
    rdi = v6554;

    // 0x141a8412e: or rdi, r11
    rdi = v6373;

    // 0x141a84131: or rdi, qword ptr [rbp - 0x50]
    rdi = v3403;

    // 0x141a84135: or rdi, r8
    rdi = v6719;

    // 0x141a84138: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5680;

    // 0x141a8413c: or rdi, rdx
    rdi = v6726;

    // 0x141a8413f: imul rcx, rdi
    rcx = v6695;

    // 0x141a84143: add rcx, rbx
    rcx = t118;

    // 0x141a8415c: mov r8, qword ptr [rbp - 0x60]
    r8 = v2979;

    // 0x141a84160: mov r14, r8
    r14 = v6774;

    // 0x141a84173: imul r15, rdi
    r15 = v6788;

    // 0x141a84187: mov r9, r12
    r9 = v6589;

    // 0x141a8419c: imul rdi, rax
    rdi = t119;

    // 0x141a841aa: add rbx, rdi
    rbx = t120;

    // 0x141a841ad: imul rbx, qword ptr [rbp - 0x120]
    rbx = t121;

    // 0x141a841bd: mov r14, rdx
    r14 = v6733;

    // 0x141a841c0: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3005;

    // 0x141a841d2: mov rdi, r14
    rdi = v6866;

    // 0x141a841d9: add rdi, rcx
    rdi = v6864;

    // 0x141a841ed: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3549;

    // 0x141a841f7: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3580;

    // 0x141a84209: or r12, r15
    r12 = v6890;

    // 0x141a84213: sub rbx, rcx
    rbx = v6940;

    // 0x141a84224: add rbx, r15
    rbx = v6944;

    // 0x141a8422b: add rdi, rbx
    rdi = v6966;

    // 0x141a8422e: sub r15, rbx
    r15 = v6954;

    // 0x141a84231: mov r12, qword ptr [rbp - 0x28]
    r12 = v6074;

    // 0x141a84239: add r15, rdi
    r15 = v6970;

    // 0x141a8424d: imul rdi, rax
    rdi = t122;

    // 0x141a8425b: add rax, rdi
    rax = t123;

    // 0x141a8425e: imul rax, qword ptr [rbp - 0x128]
    rax = t124;

    // 0x141a84277: mov r10, qword ptr [rbp - 0x10]
    r10 = v5680;

    // 0x141a8427b: mov rbx, r10
    rbx = v7057;

    // 0x141a8427e: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3031;

    // 0x141a84293: mov rax, rbx
    rax = v7063;

    // 0x141a8429a: add rax, rcx
    rax = v7061;

    // 0x141a842a7: or rsi, r8
    rsi = v7050;

    // 0x141a842bf: sub rdi, rcx
    rdi = v7120;

    // 0x141a842d0: add rdi, r14
    rdi = v7130;

    // 0x141a842d3: add rbx, r14
    rbx = v7126;

    // 0x141a842da: add rax, rdi
    rax = v7160;

    // 0x141a842dd: sub rbx, rdi
    rbx = v7152;

    // 0x141a842e4: add rbx, rax
    rbx = v7164;

    // 0x141a842f8: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3044;

    // 0x141a842fc: mov rax, rcx
    rax = v7205;

    // 0x141a842ff: imul rax, rdi
    rax = t125;

    // 0x141a84303: add rdi, rax
    rdi = t126;

    // 0x141a84306: inc rdi
    rdi = t127;

    // 0x141a84309: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4372;

    // 0x141a84311: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v4990;

    // 0x141a84318: sub rsi, rdi
    rsi = v7234;

    // 0x141a8431b: mov r8, qword ptr [rbp - 0x78]
    r8 = v4512;

    // 0x141a84323: add rsi, rdi
    rsi = v7230;

    // 0x141a84326: lea rdi, [rsi + rcx]
    rdi = v7205;

    // 0x141a84334: imul rcx, rbx
    rcx = t128;

    // 0x141a84338: sub rcx, rsi
    rcx = v7262;

    // 0x141a8433b: add rbx, rcx
    rbx = t129;

    // 0x141a8433e: inc rbx
    rbx = t130;

    // 0x141a84353: sub r14, rdi
    r14 = t131;

    // 0x141a84356: sub r14, rbx
    r14 = v7302;

    // 0x141a84363: add r15, r14
    r15 = t132;

    // 0x141a8436a: sub rax, rsi
    rax = v7209;

    // 0x141a8436d: add rdi, rbx
    rdi = v7258;

    // 0x141a84370: sub rax, rbx
    rax = v7332;

    // 0x141a84373: add rdi, r15
    rdi = v7340;

    // 0x141a84376: sub rax, r15
    rax = v7348;

    // 0x141a8437d: mov r13, r12
    r13 = v6986;

    // 0x141a84380: add rax, rdi
    rax = v7356;

    // 0x141a8438a: or r11, r10
    r11 = v7057;

    // 0x141a84397: mov rdi, qword ptr [rbp - 0x138]
    rdi = v3057;

    // 0x141a8439e: imul rax, rdi
    rax = t133;

    // 0x141a843a2: mov r10, qword ptr [rbp - 0x110]
    r10 = v3200;

    // 0x141a843a9: sub rdi, r10
    rdi = v7406;

    // 0x141a843b0: sub rax, r10
    rax = v7408;

    // 0x141a843b3: sub rax, r11
    rax = v7426;

    // 0x141a843bb: add rax, r11
    rax = v7422;

    // 0x141a843be: add rax, r10
    rax = v7412;

    // 0x141a843c8: mov r12, r9
    r12 = v6818;

    // 0x141a843d5: mov r10, qword ptr [rbp - 0x90]
    r10 = v2792;

    // 0x141a843f7: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4025;

    // 0x141a8440c: sub r10, rax
    r10 = v7477;

    // 0x141a84420: mov rbx, r10
    rbx = v7521;

    // 0x141a84423: sub rbx, r11
    rbx = v7543;

    // 0x141a84429: mov r15, r8
    r15 = v7244;

    // 0x141a84430: add r11, rsi
    r11 = v7563;

    // 0x141a84433: sub r10, r11
    r10 = v7521;

    // 0x141a84443: sub rbx, rsi
    rbx = v7545;

    // 0x141a8444a: mov r9, qword ptr [rbp - 0x40]
    r9 = v5711;

    // 0x141a84452: sub rbx, r14
    rbx = v7601;

    // 0x141a84462: add r11, rax
    r11 = v7507;

    // 0x141a84465: add r11, r14
    r11 = v7611;

    // 0x141a84472: add rax, r11
    rax = v7649;

    // 0x141a84479: add rax, rsi
    rax = v7651;

    // 0x141a8449d: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3403;

    // 0x141a844a1: imul rax, rdi
    rax = v7701;

    // 0x141a844af: imul rsi, rdi
    rsi = v7709;

    // 0x141a844c4: sub rsi, rdi
    rsi = v7711;

    // 0x141a844d9: sub rsi, r10
    rsi = v7729;

    // 0x141a844ed: sub rsi, rcx
    rsi = v7745;

    // 0x141a84501: sub rsi, r11
    rsi = v7767;

    // 0x141a84512: add rax, rdi
    rax = v7809;

    // 0x141a84515: add rax, r10
    rax = v7817;

    // 0x141a84518: add rax, rcx
    rax = v7825;

    // 0x141a8451b: add rax, r11
    rax = v7833;

    // 0x141a8451e: add rax, rsi
    rax = v7841;

    // 0x141a84539: pop rbp
    rbp = v2057;

    // 0x142a2dce9: mov rbp, rsp
    rbp = v7888;

    // 0x142a2dcf3: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x142a2dcfb: mov rsi, qword ptr [r12 + 0x1a0]
    rsi = v7682;

    // 0x142a2de53: mov rcx, qword ptr [r12 + 0x198]
    rcx = v7663;

    // 0x142a2de65: mov r8, rcx
    r8 = v8283;

    // 0x142a2de68: mov r9, rcx
    r9 = v8283;

    // 0x142a2de72: mov rcx, r8
    rcx = v8298;

    // 0x142a2de79: mov rdi, r8
    rdi = v8298;

    // 0x142a2dea1: mov r8, r9
    r8 = v8289;

    // 0x142a2dea4: mov rbx, r9
    rbx = v8289;

    // 0x142a2deae: mov rcx, r8
    rcx = v8361;

    // 0x142a2deb5: mov rdx, r8
    rdx = v8361;

    // 0x142a2ded3: mov r10, rbx
    r10 = v8352;

    // 0x142a2dedd: mov rcx, r10
    rcx = v8419;

    // 0x142a2dee4: mov r8, r10
    r8 = v8419;

    // 0x142a2df0f: mov r9, rbx
    r9 = v8352;

    // 0x142a2df12: mov r13, rbx
    r13 = v8352;

    // 0x142a2df23: mov rcx, r9
    rcx = v8500;

    // 0x142a2df2a: mov r10, r9
    r10 = v8500;

    // 0x142a2df5c: imul r15, r14
    r15 = v7973;

    // 0x142a2df60: mov r8, qword ptr [rbp - 0x30]
    r8 = v8030;

    // 0x142a2df64: imul r8, r14
    r8 = v8580;

    // 0x142a2df6c: mov r8, qword ptr [rbp - 0x18]
    r8 = v8068;

    // 0x142a2df70: imul r8, r14
    r8 = v8597;

    // 0x142a2df78: imul r11, r14
    r11 = v8106;

    // 0x142a2df80: mov r11, qword ptr [rbp - 0x28]
    r11 = v8133;

    // 0x142a2df84: imul r11, r14
    r11 = v8629;

    // 0x142a2df88: mov r8, qword ptr [rbp - 0x10]
    r8 = v8171;

    // 0x142a2df8c: imul r8, r14
    r8 = v8635;

    // 0x142a2df94: mov r8, qword ptr [rbp - 8]
    r8 = v8209;

    // 0x142a2df98: imul r8, r14
    r8 = v8652;

    // 0x142a2dfa0: mov r8, qword ptr [rbp - 0x38]
    r8 = v8247;

    // 0x142a2dfa4: imul r8, r14
    r8 = v8669;

    // 0x142a2dfac: imul rax, r14
    rax = v8329;

    // 0x142a2dfc6: mov r8, r13
    r8 = v8480;

    // 0x142a2dfd0: mov rcx, r8
    rcx = v8728;

    // 0x142a2dfd7: mov r9, r8
    r9 = v8728;

    // 0x142a2dfe1: mov rcx, qword ptr [r12]
    rcx = v6576;

    // 0x142a2dff2: mov rcx, qword ptr [r12 + 0x50]
    rcx = v6680;

    // 0x142a2dffb: mov r13, qword ptr [r12 + 0x88]
    r13 = v6746;

    // 0x142a2e003: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x142a2e00f: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x142a2e01b: mov rcx, qword ptr [r12 + 0x100]
    rcx = v6847;

    // 0x142a2e02a: mov rcx, qword ptr [r12 + 0x120]
    rcx = v7027;

    // 0x142a2e039: mov rcx, qword ptr [r12 + 0x150]
    rcx = v7378;

    // 0x142a2e048: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x142a2e05e: mov rax, qword ptr [rbp - 0x20]
    rax = v7992;

    // 0x142a2e095: mov rdx, r13
    rdx = v8796;

    // 0x142a2e098: xor rdx, rdi
    rdx = t134;

    // 0x142a2e09b: imul rdx, rdi
    rdx = t135;

    // 0x142a2e09f: mov rcx, rdx
    rcx = v8950;

    // 0x142a2e0a2: shr rcx, 0x3c
    rcx = t136;

    // 0x142a2e0a6: mov rax, rdx
    rax = v8950;

    // 0x142a2e0a9: shr rax, 0x20
    rax = t137;

    // 0x142a2e0ad: shr rax, cl
    rax = t138;

    // 0x142a2e0b0: xor rax, rdx
    rax = t139;

    // 0x142a2e0bd: mov r9, r13
    r9 = v8796;

    // 0x142a2e0c0: xor r9, r8
    r9 = t140;

    // 0x142a2e0c3: imul r9, r8
    r9 = t141;

    // 0x142a2e0c7: mov rcx, r9
    rcx = v8997;

    // 0x142a2e0ca: shr rcx, 0x3c
    rcx = t142;

    // 0x142a2e0ce: mov rsi, r9
    rsi = v8997;

    // 0x142a2e0d1: shr rsi, 0x20
    rsi = t143;

    // 0x142a2e0d5: shr rsi, cl
    rsi = t144;

    // 0x142a2e0d8: imul rax, rdi
    rax = t145;

    // 0x142a2e0dc: xor rsi, r9
    rsi = t146;

    // 0x142a2e0df: imul rsi, r8
    rsi = t147;

    // 0x142a2e0e3: xor rax, rsi
    rax = t148;

    // 0x142a2e0f0: mov r8, r13
    r8 = v8796;

    // 0x142a2e0f7: xor r8, rdx
    r8 = t149;

    // 0x142a2e0fa: imul r8, rdx
    r8 = t150;

    // 0x142a2e0fe: mov rcx, r8
    rcx = v9070;

    // 0x142a2e101: shr rcx, 0x3c
    rcx = t151;

    // 0x142a2e105: mov r9, r8
    r9 = v9070;

    // 0x142a2e108: shr r9, 0x20
    r9 = t152;

    // 0x142a2e10c: shr r9, cl
    r9 = t153;

    // 0x142a2e119: xor rcx, rax
    rcx = t154;

    // 0x142a2e11c: xor r9, r8
    r9 = t155;

    // 0x142a2e11f: imul r9, rdx
    r9 = t156;

    // 0x142a2e123: xor r9, rsi
    r9 = t157;

    // 0x142a2e130: xor rax, r9
    rax = t158;

    // 0x142a2e133: or rax, rcx
    rax = t159;

    // 0x142a2e140: mov r8, r13
    r8 = v8796;

    // 0x142a2e143: xor r8, rdx
    r8 = t160;

    // 0x142a2e146: imul r8, rdx
    r8 = t161;

    // 0x142a2e14a: mov rcx, r8
    rcx = v9153;

    // 0x142a2e14d: shr rcx, 0x3c
    rcx = t162;

    // 0x142a2e151: mov r9, r8
    r9 = v9153;

    // 0x142a2e154: shr r9, 0x20
    r9 = t163;

    // 0x142a2e158: shr r9, cl
    r9 = t164;

    // 0x142a2e15b: xor r9, r8
    r9 = t165;

    // 0x142a2e15e: imul r9, rdx
    r9 = t166;

    // 0x142a2e162: xor r9, rsi
    r9 = t167;

    // 0x142a2e16f: xor rcx, r9
    rcx = t168;

    // 0x142a2e172: mov rdx, qword ptr [rbp - 0x50]
    rdx = v7931;

    // 0x142a2e185: sub r8, r10
    r8 = v9220;

    // 0x142a2e18b: imul r8, rdi
    r8 = v9222;

    // 0x142a2e193: or rcx, rax
    rcx = t169;

    // 0x142a2e196: mov rax, r14
    rax = v8876;

    // 0x142a2e199: mov rcx, qword ptr [rbp - 0x30]
    rcx = v8582;

    // 0x142a2e1a1: mov rcx, qword ptr [rbp - 0x18]
    rcx = v8599;

    // 0x142a2e1a9: mov rcx, qword ptr [rbp - 0x58]
    rcx = v8614;

    // 0x142a2e1b9: mov rcx, qword ptr [rbp - 0x10]
    rcx = v8637;

    // 0x142a2e1c1: mov rcx, qword ptr [rbp - 8]
    rcx = v8654;

    // 0x142a2e1c9: mov rcx, qword ptr [rbp - 0x38]
    rcx = v8671;

    // 0x142a2e1d1: mov rcx, qword ptr [rbp - 0x60]
    rcx = v8686;

    // 0x142a2e1e2: sete al
    rax = t170;

    // 0x142a2e1e5: and eax, edx
    rax = t171;

    // 0x142a2e1eb: or rdi, rax
    rdi = t172;

    // 0x142a2e1ee: mov rax, qword ptr [rbp - 0x48]
    rax = v8796;

    // 0x142a2e1f2: sub rbx, rax
    rbx = t173;

    // 0x142a2e1f5: imul rbx, rdi
    rbx = t174;

    // 0x142a2e1f9: add rbx, rax
    rbx = t175;

    // 0x142a2e206: xor rax, r8
    rax = t176;

    // 0x142a2e209: imul rax, r8
    rax = t177;

    // 0x142a2e20d: mov rcx, rax
    rcx = v9369;

    // 0x142a2e210: shr rcx, 0x3c
    rcx = t178;

    // 0x142a2e214: mov rdx, rax
    rdx = v9369;

    // 0x142a2e217: shr rdx, 0x20
    rdx = t179;

    // 0x142a2e21b: shr rdx, cl
    rdx = t180;

    // 0x142a2e21e: xor rdx, rax
    rdx = t181;

    // 0x142a2e221: imul rdx, r8
    rdx = t182;

    // 0x142a2e225: xor rdx, rsi
    rdx = t183;

    // 0x142a2e232: add rcx, rdx
    rcx = t184;

    // 0x142a2e235: sub rdx, r10
    rdx = v9409;

    // 0x142a2e238: mov rax, qword ptr [rbp - 0x20]
    rax = v9232;

    // 0x142a2e23c: sub rdx, rax
    rdx = t185;

    // 0x142a2e249: add rsi, rdx
    rsi = t186;

    // 0x142a2e24c: mov r8, qword ptr [rbp - 0x68]
    r8 = v8757;

    // 0x142a2e250: add r10, r8
    r10 = v9454;

    // 0x142a2e263: mov r10, qword ptr [rbp - 8]
    r10 = v9313;

    // 0x142a2e267: imul rsi, r10
    rsi = t187;

    // 0x142a2e26b: add rax, rsi
    rax = t188;

    // 0x142a2e26e: mov rdx, qword ptr [rbp - 0x70]
    rdx = v8770;

    // 0x142a2e275: imul r9, rdi
    r9 = t189;

    // 0x142a2e279: add r9, rdx
    r9 = t190;

    // 0x142a2e285: mov rdx, qword ptr [rbp - 0x78]
    rdx = v8783;

    // 0x142a2e289: sub r11, rdx
    r11 = t191;

    // 0x142a2e28c: imul r11, rdi
    r11 = t192;

    // 0x142a2e290: add r11, rdx
    r11 = t193;

    // 0x142a2e2a0: mov rdx, qword ptr [rbp - 0x80]
    rdx = v8811;

    // 0x142a2e2a4: sub r14, rdx
    r14 = t194;

    // 0x142a2e2a7: imul r14, rdi
    r14 = t195;

    // 0x142a2e2ab: add r14, rdx
    r14 = t196;

    // 0x142a2e2b6: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v8352;

    // 0x142a2e2bd: mov rsi, qword ptr [rbp - 0x88]
    rsi = v8824;

    // 0x142a2e2c4: sub rsi, rdx
    rsi = t197;

    // 0x142a2e2c7: imul rsi, rdi
    rsi = t198;

    // 0x142a2e2cb: add rsi, rdx
    rsi = t199;

    // 0x142a2e2d6: mov rdx, qword ptr [rbp - 0x90]
    rdx = v8837;

    // 0x142a2e2dd: sub r15, rdx
    r15 = t200;

    // 0x142a2e2e0: imul r15, rdi
    r15 = t201;

    // 0x142a2e2e4: add r15, rdx
    r15 = t202;

    // 0x142a2e2ef: mov rdx, qword ptr [rbp - 0x98]
    rdx = v8850;

    // 0x142a2e2f6: sub r13, rdx
    r13 = t203;

    // 0x142a2e2f9: imul r13, rdi
    r13 = t204;

    // 0x142a2e2fd: add r13, rdx
    r13 = t205;

    // 0x142a2e308: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v8863;

    // 0x142a2e30f: mov rsi, qword ptr [rbp - 0x18]
    rsi = v9266;

    // 0x142a2e313: sub rsi, rdx
    rsi = t206;

    // 0x142a2e316: imul rsi, rdi
    rsi = t207;

    // 0x142a2e31a: add rsi, rdx
    rsi = t208;

    // 0x142a2e325: mov rdx, qword ptr [rbp - 0x10]
    rdx = v9295;

    // 0x142a2e354: imul rcx, r10
    rcx = t209;

    // 0x142a2e358: mov rsi, qword ptr [rbp - 0x28]
    rsi = v8798;

    // 0x142a2e36c: add rdx, rcx
    rdx = t210;

    // 0x142a2e381: imul rcx, rdi
    rcx = t211;

    // 0x142a2e385: add rcx, rsi
    rcx = t212;

    // 0x142a2e392: add rdx, rcx
    rdx = t213;

    // 0x142a2e395: add rdx, rax
    rdx = t214;

    // 0x142a2e39f: pop rbp
    rbp = v7883;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v9777;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v9820;

    // 0x14038d65a: mov rsp, r12
    rsp = v7473;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t215;
    zmm0 = t216;
    zmm0 = t217;
    zmm0 = t218;
    zmm0 = t219;
    zmm0 = t220;
    zmm0 = t221;
    zmm0 = t222;
    zmm0 = t223;
    zmm0 = t224;

    // 0x14038d691: mov r12, rsp
    r12 = v10691;

    // 0x14190f732: mov rax, qword ptr [r12]
    rax = v9488;

    // 0x14190f740: add rcx, rax
    rcx = t225;

    // 0x14190f751: add rdx, rax
    rdx = t226;

    // 0x14190f75c: add rcx, qword ptr [r12 + 0xc0]
    rcx = t227;

    // 0x14190f76e: add rax, rcx
    rax = t228;

    // 0x142a2dce9: mov rbp, rsp
    rbp = v10783;

    // 0x142a2dcfb: mov rsi, qword ptr [r12 + 0x1a0]
    rsi = v10744;

    // 0x142a2dd13: seta r14b
    r14 = t229;

    // 0x142a2dd21: xor rdx, rsi
    rdx = t230;

    // 0x142a2dd32: add rdx, rcx
    rdx = t231;

    // 0x142a2dd3f: add r15, rdx
    r15 = t232;

    // 0x142a2dd4c: xor rdx, rsi
    rdx = t233;

    // 0x142a2dd59: add rax, rdx
    rax = t234;

    // 0x142a2dd6a: xor rdx, rsi
    rdx = t235;

    // 0x142a2dd6d: add rdx, rcx
    rdx = t236;

    // 0x142a2dd7a: add rax, rdx
    rax = t237;

    // 0x142a2dd8b: xor rdx, rsi
    rdx = t238;

    // 0x142a2dd8e: add rdx, rcx
    rdx = t239;

    // 0x142a2dd9b: add rdi, rdx
    rdi = t240;

    // 0x142a2ddac: xor rdx, rsi
    rdx = t241;

    // 0x142a2ddaf: add rdx, rcx
    rdx = t242;

    // 0x142a2ddbc: add r11, rdx
    r11 = t243;

    // 0x142a2ddc9: xor rdx, rsi
    rdx = t244;

    // 0x142a2ddcc: add rdx, rcx
    rdx = t245;

    // 0x142a2ddd9: add rax, rdx
    rax = t246;

    // 0x142a2ddea: xor rdx, rsi
    rdx = t247;

    // 0x142a2dded: add rdx, rcx
    rdx = t248;

    // 0x142a2ddfa: add rdi, rdx
    rdi = t249;

    // 0x142a2de0b: xor rdx, rsi
    rdx = t250;

    // 0x142a2de0e: add rdx, rcx
    rdx = t251;

    // 0x142a2de1b: add rdi, rdx
    rdi = t252;

    // 0x142a2de2c: xor rdx, rsi
    rdx = t253;

    // 0x142a2de2f: add rdx, rcx
    rdx = t254;

    // 0x142a2de3c: add rdi, rdx
    rdi = t255;

    // 0x142a2de4d: xor rdx, rsi
    rdx = t256;

    // 0x142a2de50: add rdx, rcx
    rdx = t257;

    // 0x142a2de65: mov r8, rcx
    r8 = v11178;

    // 0x142a2de68: mov r9, rcx
    r9 = v11178;

    // 0x142a2de6b: xor r8, rsi
    r8 = v11180;

    // 0x142a2de72: mov rcx, r8
    rcx = v11193;

    // 0x142a2de79: mov rdi, r8
    rdi = v11193;

    // 0x142a2de8d: add rax, rdx
    rax = t258;

    // 0x142a2dea1: mov r8, r9
    r8 = v11184;

    // 0x142a2dea4: mov rbx, r9
    rbx = v11184;

    // 0x142a2dea7: xor r8, rsi
    r8 = v11243;

    // 0x142a2deae: mov rcx, r8
    rcx = v11256;

    // 0x142a2deb5: mov rdx, r8
    rdx = v11256;

    // 0x142a2ded3: mov r10, rbx
    r10 = v11247;

    // 0x142a2ded6: xor r10, r9
    r10 = v11303;

    // 0x142a2dedd: mov rcx, r10
    rcx = v11314;

    // 0x142a2dee4: mov r8, r10
    r8 = v11314;

    // 0x142a2df0f: mov r9, rbx
    r9 = v11247;

    // 0x142a2df12: mov r13, rbx
    r13 = v11247;

    // 0x142a2df1c: xor r9, rdi
    r9 = v11371;

    // 0x142a2df23: mov rcx, r9
    rcx = v11395;

    // 0x142a2df2a: mov r10, r9
    r10 = v11395;

    // 0x142a2df5c: imul r15, r14
    r15 = t259;

    // 0x142a2df60: mov r8, qword ptr [rbp - 0x30]
    r8 = v10925;

    // 0x142a2df64: imul r8, r14
    r8 = t260;

    // 0x142a2df6c: mov r8, qword ptr [rbp - 0x18]
    r8 = v10963;

    // 0x142a2df70: imul r8, r14
    r8 = t261;

    // 0x142a2df78: imul r11, r14
    r11 = t262;

    // 0x142a2df80: mov r11, qword ptr [rbp - 0x28]
    r11 = v11028;

    // 0x142a2df84: imul r11, r14
    r11 = t263;

    // 0x142a2df88: mov r8, qword ptr [rbp - 0x10]
    r8 = v11066;

    // 0x142a2df8c: imul r8, r14
    r8 = t264;

    // 0x142a2df94: mov r8, qword ptr [rbp - 8]
    r8 = v11104;

    // 0x142a2df98: imul r8, r14
    r8 = t265;

    // 0x142a2dfa0: mov r8, qword ptr [rbp - 0x38]
    r8 = v11142;

    // 0x142a2dfa4: imul r8, r14
    r8 = t266;

    // 0x142a2dfac: imul rax, r14
    rax = t267;

    // 0x142a2dfc6: mov r8, r13
    r8 = v11375;

    // 0x142a2dfc9: xor r8, rdi
    r8 = v11612;

    // 0x142a2dfd0: mov rcx, r8
    rcx = v11623;

    // 0x142a2dfd7: mov r9, r8
    r9 = v11623;

    // 0x142a2dfe1: mov rcx, qword ptr [r12]
    rcx = v10723;

    // 0x142a2dfe9: mov rcx, qword ptr [r12 + 0x48]
    rcx = v9510;

    // 0x142a2dff2: mov rcx, qword ptr [r12 + 0x50]
    rcx = v9554;

    // 0x142a2dffb: mov r13, qword ptr [r12 + 0x88]
    r13 = v9352;

    // 0x142a2e00f: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v9598;

    // 0x142a2e01b: mov rcx, qword ptr [r12 + 0x100]
    rcx = v9633;

    // 0x142a2e02a: mov rcx, qword ptr [r12 + 0x120]
    rcx = v9666;

    // 0x142a2e039: mov rcx, qword ptr [r12 + 0x150]
    rcx = v9699;

    // 0x142a2e048: mov rcx, qword ptr [r12 + 0x158]
    rcx = v9734;

    // 0x142a2e05e: mov rax, qword ptr [rbp - 0x20]
    rax = v10887;

    // 0x142a2e095: mov rdx, r13
    rdx = v11691;

    // 0x142a2e098: xor rdx, rdi
    rdx = t268;

    // 0x142a2e09b: imul rdx, rdi
    rdx = t269;

    // 0x142a2e09f: mov rcx, rdx
    rcx = v11845;

    // 0x142a2e0a2: shr rcx, 0x3c
    rcx = t270;

    // 0x142a2e0a6: mov rax, rdx
    rax = v11845;

    // 0x142a2e0a9: shr rax, 0x20
    rax = t271;

    // 0x142a2e0ad: shr rax, cl
    rax = t272;

    // 0x142a2e0b0: xor rax, rdx
    rax = t273;

    // 0x142a2e0bd: mov r9, r13
    r9 = v11691;

    // 0x142a2e0c0: xor r9, r8
    r9 = t274;

    // 0x142a2e0c3: imul r9, r8
    r9 = t275;

    // 0x142a2e0c7: mov rcx, r9
    rcx = v11892;

    // 0x142a2e0ca: shr rcx, 0x3c
    rcx = t276;

    // 0x142a2e0ce: mov rsi, r9
    rsi = v11892;

    // 0x142a2e0d1: shr rsi, 0x20
    rsi = t277;

    // 0x142a2e0d5: shr rsi, cl
    rsi = t278;

    // 0x142a2e0d8: imul rax, rdi
    rax = t279;

    // 0x142a2e0dc: xor rsi, r9
    rsi = t280;

    // 0x142a2e0df: imul rsi, r8
    rsi = t281;

    // 0x142a2e0e3: xor rax, rsi
    rax = t282;

    // 0x142a2e0f0: mov r8, r13
    r8 = v11691;

    // 0x142a2e0f7: xor r8, rdx
    r8 = t283;

    // 0x142a2e0fa: imul r8, rdx
    r8 = t284;

    // 0x142a2e0fe: mov rcx, r8
    rcx = v11965;

    // 0x142a2e101: shr rcx, 0x3c
    rcx = t285;

    // 0x142a2e105: mov r9, r8
    r9 = v11965;

    // 0x142a2e108: shr r9, 0x20
    r9 = t286;

    // 0x142a2e10c: shr r9, cl
    r9 = t287;

    // 0x142a2e119: xor rcx, rax
    rcx = t288;

    // 0x142a2e11c: xor r9, r8
    r9 = t289;

    // 0x142a2e11f: imul r9, rdx
    r9 = t290;

    // 0x142a2e123: xor r9, rsi
    r9 = t291;

    // 0x142a2e130: xor rax, r9
    rax = t292;

    // 0x142a2e133: or rax, rcx
    rax = t293;

    // 0x142a2e140: mov r8, r13
    r8 = v11691;

    // 0x142a2e143: xor r8, rdx
    r8 = t294;

    // 0x142a2e146: imul r8, rdx
    r8 = t295;

    // 0x142a2e14a: mov rcx, r8
    rcx = v12048;

    // 0x142a2e14d: shr rcx, 0x3c
    rcx = t296;

    // 0x142a2e151: mov r9, r8
    r9 = v12048;

    // 0x142a2e154: shr r9, 0x20
    r9 = t297;

    // 0x142a2e158: shr r9, cl
    r9 = t298;

    // 0x142a2e15b: xor r9, r8
    r9 = t299;

    // 0x142a2e15e: imul r9, rdx
    r9 = t300;

    // 0x142a2e162: xor r9, rsi
    r9 = t301;

    // 0x142a2e16f: xor rcx, r9
    rcx = t302;

    // 0x142a2e172: mov rdx, qword ptr [rbp - 0x50]
    rdx = v10826;

    // 0x142a2e176: mov ebx, edx
    rbx = t303;

    // 0x142a2e178: and bl, byte ptr [rbp - 0x40]
    rbx = t304;

    // 0x142a2e185: sub r8, r10
    r8 = v12116;

    // 0x142a2e188: movzx edi, bl
    rdi = t305;

    // 0x142a2e18b: imul r8, rdi
    r8 = t306;

    // 0x142a2e193: or rcx, rax
    rcx = t307;

    // 0x142a2e196: mov rax, r14
    rax = v11771;

    // 0x142a2e199: mov rcx, qword ptr [rbp - 0x30]
    rcx = v11477;

    // 0x142a2e19d: mov r13, qword ptr [rcx + r14]
    r13 = v11773;

    // 0x142a2e1a1: mov rcx, qword ptr [rbp - 0x18]
    rcx = v11494;

    // 0x142a2e1a5: mov r15, qword ptr [rcx + r14]
    r15 = v11773;

    // 0x142a2e1a9: mov rcx, qword ptr [rbp - 0x58]
    rcx = v11509;

    // 0x142a2e1ad: mov rcx, qword ptr [rcx + r14]
    rcx = v11773;

    // 0x142a2e1b5: mov rbx, qword ptr [r11 + r14]
    rbx = v11773;

    // 0x142a2e1b9: mov rcx, qword ptr [rbp - 0x10]
    rcx = v11532;

    // 0x142a2e1bd: mov r9, qword ptr [rcx + r14]
    r9 = v11773;

    // 0x142a2e1c1: mov rcx, qword ptr [rbp - 8]
    rcx = v11549;

    // 0x142a2e1c5: mov r14, qword ptr [rcx + r14]
    r14 = v11773;

    // 0x142a2e1c9: mov rcx, qword ptr [rbp - 0x38]
    rcx = v11566;

    // 0x142a2e1cd: mov r11, qword ptr [rcx + rax]
    r11 = v11773;

    // 0x142a2e1d1: mov rcx, qword ptr [rbp - 0x60]
    rcx = v11581;

    // 0x142a2e1d5: mov rax, qword ptr [rcx + rax]
    rax = v11773;

    // 0x142a2e1e2: sete al
    rax = t308;

    // 0x142a2e1e5: and eax, edx
    rax = t309;

    // 0x142a2e1eb: or rdi, rax
    rdi = t310;

    // 0x142a2e1ee: mov rax, qword ptr [rbp - 0x48]
    rax = v11691;

    // 0x142a2e1f2: sub rbx, rax
    rbx = t311;

    // 0x142a2e1f5: imul rbx, rdi
    rbx = t312;

    // 0x142a2e1f9: add rbx, rax
    rbx = t313;

    // 0x142a2e206: xor rax, r8
    rax = t314;

    // 0x142a2e209: imul rax, r8
    rax = t315;

    // 0x142a2e20d: mov rcx, rax
    rcx = v12267;

    // 0x142a2e210: shr rcx, 0x3c
    rcx = t316;

    // 0x142a2e214: mov rdx, rax
    rdx = v12267;

    // 0x142a2e217: shr rdx, 0x20
    rdx = t317;

    // 0x142a2e21b: shr rdx, cl
    rdx = t318;

    // 0x142a2e21e: xor rdx, rax
    rdx = t319;

    // 0x142a2e221: imul rdx, r8
    rdx = t320;

    // 0x142a2e225: xor rdx, rsi
    rdx = t321;

    // 0x142a2e232: add rcx, rdx
    rcx = t322;

    // 0x142a2e235: sub rdx, r10
    rdx = v12307;

    // 0x142a2e238: mov rax, qword ptr [rbp - 0x20]
    rax = v12130;

    // 0x142a2e23c: sub rdx, rax
    rdx = t323;

    // 0x142a2e249: add rsi, rdx
    rsi = t324;

    // 0x142a2e24c: mov r8, qword ptr [rbp - 0x68]
    r8 = v11652;

    // 0x142a2e250: add r10, r8
    r10 = v12352;

    // 0x142a2e253: add r10, rax
    r10 = t325;

    // 0x142a2e260: add rax, r10
    rax = t326;

    // 0x142a2e263: mov r10, qword ptr [rbp - 8]
    r10 = v12211;

    // 0x142a2e267: imul rsi, r10
    rsi = t327;

    // 0x142a2e26b: add rax, rsi
    rax = t328;

    // 0x142a2e26e: mov rdx, qword ptr [rbp - 0x70]
    rdx = v11665;

    // 0x142a2e272: sub r9, rdx
    r9 = t329;

    // 0x142a2e275: imul r9, rdi
    r9 = t330;

    // 0x142a2e279: add r9, rdx
    r9 = t331;

    // 0x142a2e285: mov rdx, qword ptr [rbp - 0x78]
    rdx = v11678;

    // 0x142a2e289: sub r11, rdx
    r11 = t332;

    // 0x142a2e28c: imul r11, rdi
    r11 = t333;

    // 0x142a2e290: add r11, rdx
    r11 = t334;

    // 0x142a2e2a0: mov rdx, qword ptr [rbp - 0x80]
    rdx = v11706;

    // 0x142a2e2a4: sub r14, rdx
    r14 = t335;

    // 0x142a2e2a7: imul r14, rdi
    r14 = t336;

    // 0x142a2e2ab: add r14, rdx
    r14 = t337;

    // 0x142a2e2b6: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v11247;

    // 0x142a2e2bd: mov rsi, qword ptr [rbp - 0x88]
    rsi = v11719;

    // 0x142a2e2c4: sub rsi, rdx
    rsi = v12517;

    // 0x142a2e2c7: imul rsi, rdi
    rsi = t338;

    // 0x142a2e2cb: add rsi, rdx
    rsi = v12527;

    // 0x142a2e2d6: mov rdx, qword ptr [rbp - 0x90]
    rdx = v11732;

    // 0x142a2e2dd: sub r15, rdx
    r15 = t339;

    // 0x142a2e2e0: imul r15, rdi
    r15 = t340;

    // 0x142a2e2e4: add r15, rdx
    r15 = t341;

    // 0x142a2e2ef: mov rdx, qword ptr [rbp - 0x98]
    rdx = v11745;

    // 0x142a2e2f6: sub r13, rdx
    r13 = t342;

    // 0x142a2e2f9: imul r13, rdi
    r13 = t343;

    // 0x142a2e2fd: add r13, rdx
    r13 = t344;

    // 0x142a2e308: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v11758;

    // 0x142a2e30f: mov rsi, qword ptr [rbp - 0x18]
    rsi = v12164;

    // 0x142a2e313: sub rsi, rdx
    rsi = t345;

    // 0x142a2e316: imul rsi, rdi
    rsi = t346;

    // 0x142a2e31a: add rsi, rdx
    rsi = t347;

    // 0x142a2e325: mov rdx, qword ptr [rbp - 0x10]
    rdx = v12193;

    // 0x142a2e33b: xor rdx, qword ptr [rbp - 0x40]
    rdx = t348;

    // 0x142a2e349: add rsi, rdx
    rsi = t349;

    // 0x142a2e354: imul rcx, r10
    rcx = t350;

    // 0x142a2e358: mov rsi, qword ptr [rbp - 0x28]
    rsi = v11693;

    // 0x142a2e35c: add r8, rsi
    r8 = t351;

    // 0x142a2e369: add rdx, r8
    rdx = t352;

    // 0x142a2e36c: add rdx, rcx
    rdx = t353;

    // 0x142a2e381: imul rcx, rdi
    rcx = t354;

    // 0x142a2e385: add rcx, rsi
    rcx = t355;

    // 0x142a2e392: add rdx, rcx
    rdx = t356;

    // 0x142a2e395: add rdx, rax
    rdx = t357;

    // 0x142a2e39f: pop rbp
    rbp = v9879;

    // 0x1403a2c49: mov rsp, r12
    rsp = v10700;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6506;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v12408;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v12452;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v12250;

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
    rax = 0x0;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v12496;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v12531;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v12564;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v12597;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v12632;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = 0x0;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403a2c59: ret
    rsp = 0x7fff001ff0d0;

    // 0x1403d9bdf: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x9b;
    *(uint64_t*)0x7fff001fee38 = 0x1403d9be4;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t358;
    *(uint8_t*)0x7fff001fee4e = t359;
    *(uint8_t*)0x7fff001fee4d = t360;
    *(uint8_t*)0x7fff001fee4c = t361;
    *(uint8_t*)0x7fff001fee4b = t362;
    *(uint8_t*)0x7fff001fee4a = t363;
    *(uint8_t*)0x7fff001fee49 = t364;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t365;
    *(uint8_t*)0x7fff001fee76 = t366;
    *(uint8_t*)0x7fff001fee75 = t367;
    *(uint8_t*)0x7fff001fee74 = t368;
    *(uint8_t*)0x7fff001fee73 = t369;
    *(uint8_t*)0x7fff001fee72 = t370;
    *(uint8_t*)0x7fff001fee71 = t371;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t372;
    *(uint8_t*)0x7fff001fee96 = t373;
    *(uint8_t*)0x7fff001fee95 = t374;
    *(uint8_t*)0x7fff001fee94 = t375;
    *(uint8_t*)0x7fff001fee93 = t376;
    *(uint8_t*)0x7fff001fee92 = t377;
    *(uint8_t*)0x7fff001fee91 = t378;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t379;
    *(uint8_t*)0x7fff001feece = t380;
    *(uint8_t*)0x7fff001feecd = t381;
    *(uint8_t*)0x7fff001feecc = t382;
    *(uint8_t*)0x7fff001feecb = t383;
    *(uint8_t*)0x7fff001feeca = t384;
    *(uint8_t*)0x7fff001feec9 = t385;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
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
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t386;
    *(uint8_t*)0x7fff001fee26 = t387;
    *(uint8_t*)0x7fff001fee25 = t388;
    *(uint8_t*)0x7fff001fee24 = t389;
    *(uint8_t*)0x7fff001fee23 = t390;
    *(uint8_t*)0x7fff001fee22 = t391;
    *(uint8_t*)0x7fff001fee21 = t392;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t393;
    *(uint8_t*)0x7fff001fef2e = t394;
    *(uint8_t*)0x7fff001fef2d = t395;
    *(uint8_t*)0x7fff001fef2c = t396;
    *(uint8_t*)0x7fff001fef2b = t397;
    *(uint8_t*)0x7fff001fef2a = t398;
    *(uint8_t*)0x7fff001fef29 = t399;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t400;
    *(uint8_t*)0x7fff001fef3e = t401;
    *(uint8_t*)0x7fff001fef3d = t402;
    *(uint8_t*)0x7fff001fef3c = t403;
    *(uint8_t*)0x7fff001fef3b = t404;
    *(uint8_t*)0x7fff001fef3a = t405;
    *(uint8_t*)0x7fff001fef39 = t406;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t407;
    *(uint8_t*)0x7fff001fef46 = t408;
    *(uint8_t*)0x7fff001fef45 = t409;
    *(uint8_t*)0x7fff001fef44 = t410;
    *(uint8_t*)0x7fff001fef43 = t411;
    *(uint8_t*)0x7fff001fef42 = t412;
    *(uint8_t*)0x7fff001fef41 = t413;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t414;
    *(uint8_t*)0x7fff001fef66 = t415;
    *(uint8_t*)0x7fff001fef65 = t416;
    *(uint8_t*)0x7fff001fef64 = t417;
    *(uint8_t*)0x7fff001fef63 = t418;
    *(uint8_t*)0x7fff001fef62 = t419;
    *(uint8_t*)0x7fff001fef61 = t420;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t421;
    *(uint8_t*)0x7fff001fef96 = t422;
    *(uint8_t*)0x7fff001fef95 = t423;
    *(uint8_t*)0x7fff001fef94 = t424;
    *(uint8_t*)0x7fff001fef93 = t425;
    *(uint8_t*)0x7fff001fef92 = t426;
    *(uint8_t*)0x7fff001fef91 = t427;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t428;
    *(uint8_t*)0x7fff001fef9e = t429;
    *(uint8_t*)0x7fff001fef9d = t430;
    *(uint8_t*)0x7fff001fef9c = t431;
    *(uint8_t*)0x7fff001fef9b = t432;
    *(uint8_t*)0x7fff001fef9a = t433;
    *(uint8_t*)0x7fff001fef99 = t434;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t435;
    *(uint8_t*)0x7fff001fefb6 = t436;
    *(uint8_t*)0x7fff001fefb5 = t437;
    *(uint8_t*)0x7fff001fefb4 = t438;
    *(uint8_t*)0x7fff001fefb3 = t439;
    *(uint8_t*)0x7fff001fefb2 = t440;
    *(uint8_t*)0x7fff001fefb1 = t441;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x1403d9bee: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142346653: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142346664: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141a83488: push rbp
    *(uint8_t*)0x7fff001fee37 = t414;
    *(uint8_t*)0x7fff001fee36 = t415;
    *(uint8_t*)0x7fff001fee35 = t416;
    *(uint8_t*)0x7fff001fee34 = t417;
    *(uint8_t*)0x7fff001fee33 = t418;
    *(uint8_t*)0x7fff001fee32 = t419;
    *(uint8_t*)0x7fff001fee31 = t420;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141a83497: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v2792;

    // 0x141a834a3: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t442;
    *(uint8_t*)0x7fff001fee1e = t443;
    *(uint8_t*)0x7fff001fee1d = t444;
    *(uint8_t*)0x7fff001fee1c = t445;
    *(uint8_t*)0x7fff001fee1b = t446;
    *(uint8_t*)0x7fff001fee1a = t447;
    *(uint8_t*)0x7fff001fee19 = t448;
    *(uint64_t*)0x7fff001fee18 = v2805;

    // 0x141a834d3: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xec6f1cc1efe57a51;

    // 0x141a834e6: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xec6f1cc1efe57a52;

    // 0x141a834e9: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v2822;

    // 0x141a834f4: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2875;

    // 0x141a8351a: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t449;
    *(uint8_t*)0x7fff001fed2e = t450;
    *(uint8_t*)0x7fff001fed2d = t451;
    *(uint8_t*)0x7fff001fed2c = t452;
    *(uint8_t*)0x7fff001fed2b = t453;
    *(uint8_t*)0x7fff001fed2a = t454;
    *(uint8_t*)0x7fff001fed29 = t455;
    *(uint64_t*)0x7fff001fed28 = v2920;

    // 0x141a83533: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t456;
    *(uint8_t*)0x7fff001fed4e = t457;
    *(uint8_t*)0x7fff001fed4d = t458;
    *(uint8_t*)0x7fff001fed4c = t459;
    *(uint8_t*)0x7fff001fed4b = t460;
    *(uint8_t*)0x7fff001fed4a = t461;
    *(uint8_t*)0x7fff001fed49 = t462;
    *(uint64_t*)0x7fff001fed48 = v2953;

    // 0x141a83542: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v2966;

    // 0x141a83551: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v2979;

    // 0x141a8355d: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t463;
    *(uint8_t*)0x7fff001fed16 = t464;
    *(uint8_t*)0x7fff001fed15 = t465;
    *(uint8_t*)0x7fff001fed14 = t466;
    *(uint8_t*)0x7fff001fed13 = t467;
    *(uint8_t*)0x7fff001fed12 = t468;
    *(uint8_t*)0x7fff001fed11 = t469;
    *(uint64_t*)0x7fff001fed10 = v2992;

    // 0x141a8356c: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v3005;

    // 0x141a83578: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t470;
    *(uint8_t*)0x7fff001fed0e = t471;
    *(uint8_t*)0x7fff001fed0d = t472;
    *(uint8_t*)0x7fff001fed0c = t473;
    *(uint8_t*)0x7fff001fed0b = t474;
    *(uint8_t*)0x7fff001fed0a = t475;
    *(uint8_t*)0x7fff001fed09 = t476;
    *(uint64_t*)0x7fff001fed08 = v3018;

    // 0x141a83587: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3031;

    // 0x141a83596: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t477;
    *(uint8_t*)0x7fff001fedde = t478;
    *(uint8_t*)0x7fff001feddd = t479;
    *(uint8_t*)0x7fff001feddc = t480;
    *(uint8_t*)0x7fff001feddb = t481;
    *(uint8_t*)0x7fff001fedda = t482;
    *(uint8_t*)0x7fff001fedd9 = t483;
    *(uint64_t*)0x7fff001fedd8 = v3044;

    // 0x141a835a2: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t484;
    *(uint8_t*)0x7fff001fecfe = t485;
    *(uint8_t*)0x7fff001fecfd = t486;
    *(uint8_t*)0x7fff001fecfc = t487;
    *(uint8_t*)0x7fff001fecfb = t488;
    *(uint8_t*)0x7fff001fecfa = t489;
    *(uint8_t*)0x7fff001fecf9 = t490;
    *(uint64_t*)0x7fff001fecf8 = v3057;

    // 0x141a836a3: mov qword ptr [rbp - 0x110], r15
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3200;

    // 0x141a836d6: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a836f0: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3403;

    // 0x141a83702: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3463;

    // 0x141a8372b: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3503;

    // 0x141a8373b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xac02a7978c459b8a;

    // 0x141a83759: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3549;

    // 0x141a83774: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3580;

    // 0x141a8377b: cmp r9, rsi
    *(bytes<0>*)<sym> = v3569;

    // 0x141a837eb: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = 0x27;
    *(uint8_t*)0x7fff001fed1e = 0xf1;
    *(uint8_t*)0x7fff001fed1d = 0x86;
    *(uint8_t*)0x7fff001fed1c = 0x47;
    *(uint8_t*)0x7fff001fed1b = 0x99;
    *(uint8_t*)0x7fff001fed1a = 0x86;
    *(uint8_t*)0x7fff001fed19 = 0x3d;
    *(uint64_t*)0x7fff001fed18 = v3732;

    // 0x141a83875: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v3897;

    // 0x141a83879: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v3541;

    // 0x141a838d0: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x7cd91e013c391866;

    // 0x141a838e0: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v4025;

    // 0x141a83910: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0x49;
    *(uint8_t*)0x7fff001fed36 = 0x7;
    *(uint8_t*)0x7fff001fed35 = 0x91;
    *(uint8_t*)0x7fff001fed34 = 0x4b;
    *(uint8_t*)0x7fff001fed33 = 0x5a;
    *(uint8_t*)0x7fff001fed32 = 0x7f;
    *(uint8_t*)0x7fff001fed31 = 0xc3;
    *(uint64_t*)0x7fff001fed30 = v4094;

    // 0x141a8391d: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v2673;

    // 0x141a839a3: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4266;

    // 0x141a839e6: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0xb2;
    *(uint8_t*)0x7fff001fed6e = 0x48;
    *(uint8_t*)0x7fff001fed6d = 0x37;
    *(uint8_t*)0x7fff001fed6c = 0xc7;
    *(uint8_t*)0x7fff001fed6b = 0xa7;
    *(uint8_t*)0x7fff001fed6a = 0x8;
    *(uint8_t*)0x7fff001fed69 = 0x6c;
    *(uint64_t*)0x7fff001fed68 = v4348;

    // 0x141a839fa: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v4372;

    // 0x141a83a5f: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x5a;
    *(uint8_t*)0x7fff001fed76 = 0xa8;
    *(uint8_t*)0x7fff001fed75 = 0x49;
    *(uint8_t*)0x7fff001fed74 = 0x39;
    *(uint8_t*)0x7fff001fed73 = 0x77;
    *(uint8_t*)0x7fff001fed72 = 0xf0;
    *(uint8_t*)0x7fff001fed71 = 0x38;
    *(uint64_t*)0x7fff001fed70 = v4488;

    // 0x141a83a76: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v4512;

    // 0x141a83aa9: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x74;
    *(uint8_t*)0x7fff001fed56 = 0x2a;
    *(uint8_t*)0x7fff001fed55 = 0x1b;
    *(uint8_t*)0x7fff001fed54 = 0xf6;
    *(uint8_t*)0x7fff001fed53 = 0x21;
    *(uint8_t*)0x7fff001fed52 = 0xd6;
    *(uint8_t*)0x7fff001fed51 = 0x8b;
    *(uint64_t*)0x7fff001fed50 = v4583;

    // 0x141a83ab6: mov qword ptr [rbp - 0xa8], r11
    *(uint64_t*)0x7fff001fed88 = v4404;

    // 0x141a83ad1: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4640;

    // 0x141a83adc: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4655;

    // 0x141a83af3: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v4678;

    // 0x141a83b53: mov eax, edx
    *(bytes<0>*)<sym> = t491;

    // 0x141a83b55: and eax, ebx
    *(bytes<0>*)<sym> = t492;

    // 0x141a83b57: mov r9d, r10d
    *(bytes<0>*)<sym> = t493;

    // 0x141a83b5a: and r9d, ebx
    *(bytes<0>*)<sym> = t494;

    // 0x141a83b5d: mov r11d, r14d
    *(bytes<0>*)<sym> = t495;

    // 0x141a83b60: shr r11d, 0x1c
    *(bytes<0>*)<sym> = t496;

    // 0x141a83b64: lea esi, [r10 + r14]
    *(bytes<0>*)<sym> = t497;

    // 0x141a83b68: and esi, ebx
    *(bytes<0>*)<sym> = t498;

    // 0x141a83b6c: cmp r9d, esi
    *(bytes<0>*)<sym> = t499;

    // 0x141a83b72: add r11d, ecx
    *(bytes<0>*)<sym> = t500;

    // 0x141a83b75: add edx, r11d
    *(bytes<0>*)<sym> = t501;

    // 0x141a83b7b: and r9d, ebx
    *(bytes<0>*)<sym> = t502;

    // 0x141a83b7e: cmp eax, r9d
    *(bytes<0>*)<sym> = t503;

    // 0x141a83b84: test r11d, r11d
    *(bytes<0>*)<sym> = v4839;

    // 0x141a83b93: add r10d, r14d
    *(bytes<0>*)<sym> = t504;

    // 0x141a83b96: dec r10d
    *(bytes<0>*)<sym> = t505;

    // 0x141a83b99: and r10d, ebx
    *(bytes<0>*)<sym> = t506;

    // 0x141a83b9e: cmp esi, r10d
    *(bytes<0>*)<sym> = t507;

    // 0x141a83ba4: lea r10d, [rax + rdx]
    *(bytes<0>*)<sym> = t508;

    // 0x141a83ba8: dec r10d
    *(bytes<0>*)<sym> = t509;

    // 0x141a83bab: and r10d, ebx
    *(bytes<0>*)<sym> = t510;

    // 0x141a83bae: cmp r9d, r10d
    *(bytes<0>*)<sym> = t511;

    // 0x141a83bce: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0xdc;
    *(uint8_t*)0x7fff001fed66 = 0x80;
    *(uint8_t*)0x7fff001fed65 = 0xe0;
    *(uint8_t*)0x7fff001fed64 = 0xe8;
    *(uint8_t*)0x7fff001fed63 = 0xea;
    *(uint8_t*)0x7fff001fed62 = 0x51;
    *(uint8_t*)0x7fff001fed61 = 0x64;
    *(uint64_t*)0x7fff001fed60 = v4990;

    // 0x141a83be6: mov r15d, r10d
    *(bytes<0>*)<sym> = t512;

    // 0x141a83c03: movzx ecx, cl
    *(bytes<0>*)<sym> = t513;
    *(bytes<0>*)<sym> = t514;

    // 0x141a83d2e: mov qword ptr [rcx + rdi], r9
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x1;
    *(uint8_t*)0x7fff001fecf3 = 0x40;
    *(uint8_t*)0x7fff001fecf2 = 0x1b;
    *(uint8_t*)0x7fff001fecf1 = 0xd;
    *(uint64_t*)0x7fff001fecf0 = v5417;

    // 0x141a83dff: movzx eax, r10b
    *(bytes<0>*)<sym> = t515;

    // 0x141a83e09: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v5680;

    // 0x141a83e11: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v5698;

    // 0x141a83e18: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v5711;

    // 0x141a83f61: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v6087;

    // 0x141a83fe3: and edi, 0x6c8e6a
    *(bytes<0>*)<sym> = t516;

    // 0x141a83fec: cmp rdx, r11
    *(bytes<0>*)<sym> = t517;

    // 0x141a83ff3: or r15d, edi
    *(bytes<0>*)<sym> = t518;

    // 0x141a83ff6: cmp r11, rsi
    *(bytes<0>*)<sym> = t519;

    // 0x141a83ff9: adc ebx, 0
    *(bytes<0>*)<sym> = t520;

    // 0x141a83ffc: sub ebx, r15d
    *(bytes<0>*)<sym> = t521;

    // 0x141a83fff: add ebx, 0x364735
    *(bytes<0>*)<sym> = t522;

    // 0x141a8409a: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v6074;

    // 0x141a840a1: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v6536;

    // 0x141a840cc: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v6576;

    // 0x141a840d7: mov qword ptr [r12], rdi
    *(uint64_t*)0x7fff001fee40 = v6576;

    // 0x141a840db: mov qword ptr [r12 + 8], r14
    *(uint8_t*)0x7fff001fee4f = t523;
    *(uint8_t*)0x7fff001fee4e = t524;
    *(uint8_t*)0x7fff001fee4d = t525;
    *(uint8_t*)0x7fff001fee4c = t526;
    *(uint8_t*)0x7fff001fee4b = t527;
    *(uint8_t*)0x7fff001fee4a = t528;
    *(uint8_t*)0x7fff001fee49 = t529;
    *(uint64_t*)0x7fff001fee48 = v6506;

    // 0x141a840ef: movzx r14d, al
    *(bytes<0>*)<sym> = t530;
    *(bytes<0>*)<sym> = t531;

    // 0x141a840f7: and eax, r14d
    *(bytes<0>*)<sym> = t532;

    // 0x141a84120: mov qword ptr [r12 + 0x50], r14
    *(uint8_t*)0x7fff001fee97 = t533;
    *(uint8_t*)0x7fff001fee96 = t534;
    *(uint8_t*)0x7fff001fee95 = t535;
    *(uint8_t*)0x7fff001fee94 = t536;
    *(uint8_t*)0x7fff001fee93 = t537;
    *(uint8_t*)0x7fff001fee92 = t538;
    *(uint8_t*)0x7fff001fee91 = t539;
    *(uint64_t*)0x7fff001fee90 = v6680;

    // 0x141a84146: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t540;
    *(uint8_t*)0x7fff001feece = t541;
    *(uint8_t*)0x7fff001feecd = t542;
    *(uint8_t*)0x7fff001feecc = t543;
    *(uint8_t*)0x7fff001feecb = t544;
    *(uint8_t*)0x7fff001feeca = t545;
    *(uint8_t*)0x7fff001feec9 = t546;
    *(uint64_t*)0x7fff001feec8 = v6746;

    // 0x141a8418a: mov qword ptr [r12 + 0xf0], rdi
    *(uint64_t*)0x7fff001fef30 = v6810;

    // 0x141a841b5: mov qword ptr [r12 + 0x100], rbx
    *(uint8_t*)0x7fff001fef47 = t547;
    *(uint8_t*)0x7fff001fef46 = t548;
    *(uint8_t*)0x7fff001fef45 = t549;
    *(uint8_t*)0x7fff001fef44 = t550;
    *(uint8_t*)0x7fff001fef43 = t551;
    *(uint8_t*)0x7fff001fef42 = t552;
    *(uint8_t*)0x7fff001fef41 = t553;
    *(uint64_t*)0x7fff001fef40 = v6847;

    // 0x141a841f4: cmp r15, rdx
    *(bytes<0>*)<sym> = v6890;

    // 0x141a8423c: mov qword ptr [r9 + 0x108], r15
    *(uint64_t*)0x7fff001fef48 = v6992;

    // 0x141a84266: mov qword ptr [r9 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t554;
    *(uint8_t*)0x7fff001fef66 = t555;
    *(uint8_t*)0x7fff001fef65 = t556;
    *(uint8_t*)0x7fff001fef64 = t557;
    *(uint8_t*)0x7fff001fef63 = t558;
    *(uint8_t*)0x7fff001fef62 = t559;
    *(uint8_t*)0x7fff001fef61 = t560;
    *(uint64_t*)0x7fff001fef60 = v7027;

    // 0x141a8429d: cmp r8, rdx
    *(bytes<0>*)<sym> = v7050;

    // 0x141a842e7: mov qword ptr [r9 + 0x128], rbx
    *(uint64_t*)0x7fff001fef68 = v7184;

    // 0x141a84383: mov qword ptr [r9 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t561;
    *(uint8_t*)0x7fff001fef96 = t562;
    *(uint8_t*)0x7fff001fef95 = t563;
    *(uint8_t*)0x7fff001fef94 = t564;
    *(uint8_t*)0x7fff001fef93 = t565;
    *(uint8_t*)0x7fff001fef92 = t566;
    *(uint8_t*)0x7fff001fef91 = t567;
    *(uint64_t*)0x7fff001fef90 = v7378;

    // 0x141a843c1: mov qword ptr [r9 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v7454;

    // 0x141a8447c: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7663;

    // 0x141a8448b: mov qword ptr [r12 + 0x1a0], rdi
    *(uint64_t*)0x7fff001fefe0 = v7682;

    // 0x142a2dce8: push rbp
    *(uint8_t*)0x7fff001fee37 = t568;
    *(uint8_t*)0x7fff001fee36 = t569;
    *(uint8_t*)0x7fff001fee35 = t570;
    *(uint8_t*)0x7fff001fee34 = t571;
    *(uint8_t*)0x7fff001fee33 = t572;
    *(uint8_t*)0x7fff001fee32 = t573;
    *(uint8_t*)0x7fff001fee31 = t574;
    *(uint64_t*)0x7fff001fee30 = v7883;

    // 0x142a2dd10: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x1a22019f8a945424;

    // 0x142a2dd24: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0xf5;
    *(uint8_t*)0x7fff001fedf6 = 0x9e;
    *(uint8_t*)0x7fff001fedf5 = 0x88;
    *(uint8_t*)0x7fff001fedf4 = 0x72;
    *(uint8_t*)0x7fff001fedf3 = 0xf4;
    *(uint8_t*)0x7fff001fedf2 = 0xa;
    *(uint8_t*)0x7fff001fedf1 = 0x8b;
    *(uint64_t*)0x7fff001fedf0 = v7912;

    // 0x142a2dd5c: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v7992;

    // 0x142a2dd7d: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v8030;

    // 0x142a2dd9e: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v8068;

    // 0x142a2dddc: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v8133;

    // 0x142a2ddfd: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v8171;

    // 0x142a2de1e: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v8209;

    // 0x142a2de3f: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v8247;

    // 0x142a2df15: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = 0xde;
    *(uint8_t*)0x7fff001fed8e = 0xef;
    *(uint8_t*)0x7fff001fed8d = 0xc8;
    *(uint8_t*)0x7fff001fed8c = 0xd8;
    *(uint8_t*)0x7fff001fed8b = 0x42;
    *(uint8_t*)0x7fff001fed8a = 0x6b;
    *(uint8_t*)0x7fff001fed89 = 0x5c;
    *(uint64_t*)0x7fff001fed88 = v8352;

    // 0x142a2df58: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7931;

    // 0x142a2df68: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x3;
    *(uint64_t*)0x7fff001fee00 = v8582;

    // 0x142a2df74: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v8599;

    // 0x142a2df7c: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x3;
    *(uint64_t*)0x7fff001fedd8 = v8614;

    // 0x142a2df90: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v8637;

    // 0x142a2df9c: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v8654;

    // 0x142a2dfa8: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x3;
    *(uint64_t*)0x7fff001fedf8 = v8671;

    // 0x142a2dfb0: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x3;
    *(uint64_t*)0x7fff001fedd0 = v8686;

    // 0x142a2dfe5: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x96;
    *(uint8_t*)0x7fff001fedce = 0xbb;
    *(uint8_t*)0x7fff001fedcd = 0xe1;
    *(uint8_t*)0x7fff001fedcc = 0x12;
    *(uint8_t*)0x7fff001fedcb = 0xd7;
    *(uint8_t*)0x7fff001fedca = 0xd9;
    *(uint8_t*)0x7fff001fedc9 = 0xd5;
    *(uint64_t*)0x7fff001fedc8 = v8757;

    // 0x142a2dfee: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x60;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x4;
    *(uint64_t*)0x7fff001fedc0 = v8770;

    // 0x142a2dff7: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t575;
    *(uint8_t*)0x7fff001fedbe = t576;
    *(uint8_t*)0x7fff001fedbd = t577;
    *(uint8_t*)0x7fff001fedbc = t578;
    *(uint8_t*)0x7fff001fedbb = t579;
    *(uint8_t*)0x7fff001fedba = t580;
    *(uint8_t*)0x7fff001fedb9 = t581;
    *(uint64_t*)0x7fff001fedb8 = v8783;

    // 0x142a2e00b: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x1;
    *(uint8_t*)0x7fff001fee0b = 0x40;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x3d;
    *(uint64_t*)0x7fff001fee08 = v8798;

    // 0x142a2e017: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t582;
    *(uint8_t*)0x7fff001fedb6 = t583;
    *(uint8_t*)0x7fff001fedb5 = t584;
    *(uint8_t*)0x7fff001fedb4 = t585;
    *(uint8_t*)0x7fff001fedb3 = t586;
    *(uint8_t*)0x7fff001fedb2 = t587;
    *(uint8_t*)0x7fff001fedb1 = t588;
    *(uint64_t*)0x7fff001fedb0 = v8811;

    // 0x142a2e023: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t589;
    *(uint8_t*)0x7fff001fedae = t590;
    *(uint8_t*)0x7fff001fedad = t591;
    *(uint8_t*)0x7fff001fedac = t592;
    *(uint8_t*)0x7fff001fedab = t593;
    *(uint8_t*)0x7fff001fedaa = t594;
    *(uint8_t*)0x7fff001feda9 = t595;
    *(uint64_t*)0x7fff001feda8 = v8824;

    // 0x142a2e032: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t596;
    *(uint8_t*)0x7fff001feda6 = t597;
    *(uint8_t*)0x7fff001feda5 = t598;
    *(uint8_t*)0x7fff001feda4 = t599;
    *(uint8_t*)0x7fff001feda3 = t600;
    *(uint8_t*)0x7fff001feda2 = t601;
    *(uint8_t*)0x7fff001feda1 = t602;
    *(uint64_t*)0x7fff001feda0 = v8837;

    // 0x142a2e041: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t603;
    *(uint8_t*)0x7fff001fed9e = t604;
    *(uint8_t*)0x7fff001fed9d = t605;
    *(uint8_t*)0x7fff001fed9c = t606;
    *(uint8_t*)0x7fff001fed9b = t607;
    *(uint8_t*)0x7fff001fed9a = t608;
    *(uint8_t*)0x7fff001fed99 = t609;
    *(uint64_t*)0x7fff001fed98 = v8850;

    // 0x142a2e050: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t610;
    *(uint8_t*)0x7fff001fed96 = t611;
    *(uint8_t*)0x7fff001fed95 = t612;
    *(uint8_t*)0x7fff001fed94 = t613;
    *(uint8_t*)0x7fff001fed93 = t614;
    *(uint8_t*)0x7fff001fed92 = t615;
    *(uint8_t*)0x7fff001fed91 = t616;
    *(uint64_t*)0x7fff001fed90 = v8863;

    // 0x142a2e062: mov qword ptr [r15 + r14], rax
    *(uint64_t*)0x7fff001ff080 = v8878;

    // 0x142a2e07d: cmp r9, rax
    *(bytes<0>*)<sym> = 0xfc4756f9a4428ed4;

    // 0x142a2e0f3: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = t617;
    *(uint8_t*)0x7fff001fedee = t618;
    *(uint8_t*)0x7fff001feded = t619;
    *(uint8_t*)0x7fff001fedec = t620;
    *(uint8_t*)0x7fff001fedeb = t621;
    *(uint8_t*)0x7fff001fedea = t622;
    *(uint8_t*)0x7fff001fede9 = t623;
    *(uint64_t*)0x7fff001fede8 = v8796;

    // 0x142a2e18f: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x44;
    *(uint8_t*)0x7fff001fee16 = 0x97;
    *(uint8_t*)0x7fff001fee15 = 0x67;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x4f;
    *(uint8_t*)0x7fff001fee12 = 0x55;
    *(uint8_t*)0x7fff001fee11 = 0xca;
    *(uint64_t*)0x7fff001fee10 = v9232;

    // 0x142a2e1b1: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v9266;

    // 0x142a2e1d9: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9295;

    // 0x142a2e1e5: and eax, edx
    *(bytes<0>*)<sym> = t624;

    // 0x142a2e1e7: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t625;
    *(uint8_t*)0x7fff001fee2e = t626;
    *(uint8_t*)0x7fff001fee2d = t627;
    *(uint8_t*)0x7fff001fee2c = t628;
    *(uint8_t*)0x7fff001fee2b = t629;
    *(uint8_t*)0x7fff001fee2a = t630;
    *(uint8_t*)0x7fff001fee29 = t631;
    *(uint64_t*)0x7fff001fee28 = v9313;

    // 0x142a2e27c: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t632;
    *(uint8_t*)0x7fff001fee46 = t633;
    *(uint8_t*)0x7fff001fee45 = t634;
    *(uint8_t*)0x7fff001fee44 = t635;
    *(uint8_t*)0x7fff001fee43 = t636;
    *(uint8_t*)0x7fff001fee42 = t637;
    *(uint8_t*)0x7fff001fee41 = t638;
    *(uint64_t*)0x7fff001fee40 = v9488;

    // 0x142a2e280: mov qword ptr [r12 + 0x48], r9
    *(uint8_t*)0x7fff001fee8f = t639;
    *(uint8_t*)0x7fff001fee8e = t640;
    *(uint8_t*)0x7fff001fee8d = t641;
    *(uint8_t*)0x7fff001fee8c = t642;
    *(uint8_t*)0x7fff001fee8b = t643;
    *(uint8_t*)0x7fff001fee8a = t644;
    *(uint8_t*)0x7fff001fee89 = t645;
    *(uint64_t*)0x7fff001fee88 = v9510;

    // 0x142a2e293: mov qword ptr [r12 + 0x50], r11
    *(uint8_t*)0x7fff001fee97 = t646;
    *(uint8_t*)0x7fff001fee96 = t647;
    *(uint8_t*)0x7fff001fee95 = t648;
    *(uint8_t*)0x7fff001fee94 = t649;
    *(uint8_t*)0x7fff001fee93 = t650;
    *(uint8_t*)0x7fff001fee92 = t651;
    *(uint8_t*)0x7fff001fee91 = t652;
    *(uint64_t*)0x7fff001fee90 = v9554;

    // 0x142a2e298: mov qword ptr [r12 + 0x88], rbx
    *(uint8_t*)0x7fff001feecf = t653;
    *(uint8_t*)0x7fff001feece = t654;
    *(uint8_t*)0x7fff001feecd = t655;
    *(uint8_t*)0x7fff001feecc = t656;
    *(uint8_t*)0x7fff001feecb = t657;
    *(uint8_t*)0x7fff001feeca = t658;
    *(uint8_t*)0x7fff001feec9 = t659;
    *(uint64_t*)0x7fff001feec8 = v9352;

    // 0x142a2e2ae: mov qword ptr [r12 + 0xf8], r14
    *(uint8_t*)0x7fff001fef3f = t660;
    *(uint8_t*)0x7fff001fef3e = t661;
    *(uint8_t*)0x7fff001fef3d = t662;
    *(uint8_t*)0x7fff001fef3c = t663;
    *(uint8_t*)0x7fff001fef3b = t664;
    *(uint8_t*)0x7fff001fef3a = t665;
    *(uint8_t*)0x7fff001fef39 = t666;
    *(uint64_t*)0x7fff001fef38 = v9598;

    // 0x142a2e2ce: mov qword ptr [r12 + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t667;
    *(uint8_t*)0x7fff001fef46 = t668;
    *(uint8_t*)0x7fff001fef45 = t669;
    *(uint8_t*)0x7fff001fef44 = t670;
    *(uint8_t*)0x7fff001fef43 = t671;
    *(uint8_t*)0x7fff001fef42 = t672;
    *(uint8_t*)0x7fff001fef41 = t673;
    *(uint64_t*)0x7fff001fef40 = v9633;

    // 0x142a2e2e7: mov qword ptr [r12 + 0x120], r15
    *(uint8_t*)0x7fff001fef67 = t674;
    *(uint8_t*)0x7fff001fef66 = t675;
    *(uint8_t*)0x7fff001fef65 = t676;
    *(uint8_t*)0x7fff001fef64 = t677;
    *(uint8_t*)0x7fff001fef63 = t678;
    *(uint8_t*)0x7fff001fef62 = t679;
    *(uint8_t*)0x7fff001fef61 = t680;
    *(uint64_t*)0x7fff001fef60 = v9666;

    // 0x142a2e300: mov qword ptr [r12 + 0x150], r13
    *(uint8_t*)0x7fff001fef97 = t681;
    *(uint8_t*)0x7fff001fef96 = t682;
    *(uint8_t*)0x7fff001fef95 = t683;
    *(uint8_t*)0x7fff001fef94 = t684;
    *(uint8_t*)0x7fff001fef93 = t685;
    *(uint8_t*)0x7fff001fef92 = t686;
    *(uint8_t*)0x7fff001fef91 = t687;
    *(uint64_t*)0x7fff001fef90 = v9699;

    // 0x142a2e31d: mov qword ptr [r12 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t688;
    *(uint8_t*)0x7fff001fef9e = t689;
    *(uint8_t*)0x7fff001fef9d = t690;
    *(uint8_t*)0x7fff001fef9c = t691;
    *(uint8_t*)0x7fff001fef9b = t692;
    *(uint8_t*)0x7fff001fef9a = t693;
    *(uint8_t*)0x7fff001fef99 = t694;
    *(uint64_t*)0x7fff001fef98 = v9734;

    // 0x142a2e329: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v9753;

    // 0x142a2e34c: mov qword ptr [r12 + 0x1a0], rsi
    *(uint64_t*)0x7fff001fefe0 = v9777;

    // 0x142a2e36f: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = t695;
    *(uint8_t*)0x7fff001fefee = t696;
    *(uint8_t*)0x7fff001fefed = t697;
    *(uint8_t*)0x7fff001fefec = t698;
    *(uint8_t*)0x7fff001fefeb = t699;
    *(uint8_t*)0x7fff001fefea = t700;
    *(uint8_t*)0x7fff001fefe9 = t701;
    *(uint64_t*)0x7fff001fefe8 = v9820;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v9883;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff09f = 0x0;
    *(uint8_t*)0x7fff001ff09e = 0x0;
    *(uint8_t*)0x7fff001ff09d = 0x0;
    *(uint8_t*)0x7fff001ff09c = 0x0;
    *(uint8_t*)0x7fff001ff09b = 0x0;
    *(uint8_t*)0x7fff001ff09a = 0x0;
    *(uint8_t*)0x7fff001ff099 = 0x0;
    *(uint128_t*)0x7fff001ff098 = 0x0;
    *(uint8_t*)0x7fff001ff097 = 0x0;
    *(uint8_t*)0x7fff001ff096 = 0x0;
    *(uint8_t*)0x7fff001ff095 = 0x0;
    *(uint8_t*)0x7fff001ff094 = 0x0;
    *(uint8_t*)0x7fff001ff093 = 0x0;
    *(uint8_t*)0x7fff001ff092 = 0x0;
    *(uint8_t*)0x7fff001ff091 = 0x0;
    *(uint8_t*)0x7fff001ff090 = 0x0;
    *(uint8_t*)0x7fff001ff08f = 0x0;
    *(uint8_t*)0x7fff001ff08e = 0x0;
    *(uint8_t*)0x7fff001ff08d = 0x0;
    *(uint8_t*)0x7fff001ff08c = 0x0;
    *(uint8_t*)0x7fff001ff08b = 0x0;
    *(uint8_t*)0x7fff001ff08a = 0x0;
    *(uint8_t*)0x7fff001ff089 = 0x0;
    *(uint128_t*)0x7fff001ff088 = 0x0;
    *(uint8_t*)0x7fff001ff087 = 0x0;
    *(uint8_t*)0x7fff001ff086 = 0x0;
    *(uint8_t*)0x7fff001ff085 = 0x0;
    *(uint8_t*)0x7fff001ff084 = 0x0;
    *(uint8_t*)0x7fff001ff083 = 0x0;
    *(uint8_t*)0x7fff001ff082 = 0x0;
    *(uint8_t*)0x7fff001ff081 = 0x0;
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x0;
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint128_t*)0x7fff001ff078 = 0x0;
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x0;
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x0;
    *(uint8_t*)0x7fff001ff071 = 0x0;
    *(uint8_t*)0x7fff001ff070 = 0x0;
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x0;
    *(uint8_t*)0x7fff001ff06c = 0x0;
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x0;
    *(uint8_t*)0x7fff001ff069 = 0x0;
    *(uint128_t*)0x7fff001ff068 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t702;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff067 = v9743;
    *(uint8_t*)0x7fff001ff066 = v9744;
    *(uint8_t*)0x7fff001ff065 = v9745;
    *(uint8_t*)0x7fff001ff064 = v9746;
    *(uint8_t*)0x7fff001ff063 = v9747;
    *(uint8_t*)0x7fff001ff062 = v9748;
    *(uint8_t*)0x7fff001ff061 = v9749;
    *(uint8_t*)0x7fff001ff05f = v9708;
    *(uint8_t*)0x7fff001ff05e = v9709;
    *(uint8_t*)0x7fff001ff05d = v9710;
    *(uint8_t*)0x7fff001ff05c = v9711;
    *(uint8_t*)0x7fff001ff05b = v9712;
    *(uint8_t*)0x7fff001ff05a = v9713;
    *(uint8_t*)0x7fff001ff059 = v9714;
    *(uint128_t*)0x7fff001ff058 = v10029;
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x0;
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint8_t*)0x7fff001ff050 = 0x0;
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint128_t*)0x7fff001ff048 = 0x0;
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint8_t*)0x7fff001ff040 = 0x0;
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint128_t*)0x7fff001ff038 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t703;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff037 = v7193;
    *(uint8_t*)0x7fff001ff036 = v7194;
    *(uint8_t*)0x7fff001ff035 = v7195;
    *(uint8_t*)0x7fff001ff034 = v7196;
    *(uint8_t*)0x7fff001ff033 = v7197;
    *(uint8_t*)0x7fff001ff032 = v7198;
    *(uint8_t*)0x7fff001ff031 = v7199;
    *(uint8_t*)0x7fff001ff030 = v7200;
    *(uint8_t*)0x7fff001ff02f = v9675;
    *(uint8_t*)0x7fff001ff02e = v9676;
    *(uint8_t*)0x7fff001ff02d = v9677;
    *(uint8_t*)0x7fff001ff02c = v9678;
    *(uint8_t*)0x7fff001ff02b = v9679;
    *(uint8_t*)0x7fff001ff02a = v9680;
    *(uint8_t*)0x7fff001ff029 = v9681;
    *(uint128_t*)0x7fff001ff028 = v10120;
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint128_t*)0x7fff001ff018 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t704;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff017 = v7001;
    *(uint8_t*)0x7fff001ff016 = v7002;
    *(uint8_t*)0x7fff001ff015 = v7003;
    *(uint8_t*)0x7fff001ff014 = v7004;
    *(uint8_t*)0x7fff001ff013 = v7005;
    *(uint8_t*)0x7fff001ff012 = v7006;
    *(uint8_t*)0x7fff001ff011 = v7007;
    *(uint8_t*)0x7fff001ff010 = v7008;
    *(uint8_t*)0x7fff001ff00f = v9642;
    *(uint8_t*)0x7fff001ff00e = v9643;
    *(uint8_t*)0x7fff001ff00d = v9644;
    *(uint8_t*)0x7fff001ff00c = v9645;
    *(uint8_t*)0x7fff001ff00b = v9646;
    *(uint8_t*)0x7fff001ff00a = v9647;
    *(uint8_t*)0x7fff001ff009 = v9648;
    *(uint128_t*)0x7fff001ff008 = v10181;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t705;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff007 = v9607;
    *(uint8_t*)0x7fff001ff006 = v9608;
    *(uint8_t*)0x7fff001ff005 = v9609;
    *(uint8_t*)0x7fff001ff004 = v9610;
    *(uint8_t*)0x7fff001ff003 = v9611;
    *(uint8_t*)0x7fff001ff002 = v9612;
    *(uint8_t*)0x7fff001ff001 = v9613;
    *(uint8_t*)0x7fff001fefff = v6821;
    *(uint8_t*)0x7fff001feffe = v6822;
    *(uint8_t*)0x7fff001feffd = v6823;
    *(uint8_t*)0x7fff001feffc = v6824;
    *(uint8_t*)0x7fff001feffb = v6825;
    *(uint8_t*)0x7fff001feffa = v6826;
    *(uint8_t*)0x7fff001feff9 = v6827;
    *(uint128_t*)0x7fff001feff8 = v10212;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t706;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feff7 = v2450;
    *(uint8_t*)0x7fff001feff6 = v2451;
    *(uint8_t*)0x7fff001feff5 = v2452;
    *(uint8_t*)0x7fff001feff4 = v2453;
    *(uint8_t*)0x7fff001feff3 = v2454;
    *(uint8_t*)0x7fff001feff2 = v2455;
    *(uint8_t*)0x7fff001feff1 = v2456;
    *(uint8_t*)0x7fff001feff0 = v2457;
    *(uint8_t*)0x7fff001fefef = v2431;
    *(uint8_t*)0x7fff001fefee = v2432;
    *(uint8_t*)0x7fff001fefed = v2433;
    *(uint8_t*)0x7fff001fefec = v2434;
    *(uint8_t*)0x7fff001fefeb = v2435;
    *(uint8_t*)0x7fff001fefea = v2436;
    *(uint8_t*)0x7fff001fefe9 = v2437;
    *(uint128_t*)0x7fff001fefe8 = v10243;
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint128_t*)0x7fff001fefd8 = 0x0;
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
    *(uint8_t*)0x7fff001fefcc = 0x1;
    *(uint8_t*)0x7fff001fefcb = 0x40;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x3d;
    *(uint128_t*)0x7fff001fefc8 = 0x140003dc3;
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
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x7f;
    *(uint8_t*)0x7fff001fefb4 = 0xff;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x1f;
    *(uint8_t*)0x7fff001fefb1 = 0xf0;
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x7fff001ff0000000000000000000;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint128_t*)0x7fff001fef98 = 0x2;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t707;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef97 = v9574;
    *(uint8_t*)0x7fff001fef96 = v9575;
    *(uint8_t*)0x7fff001fef95 = v9576;
    *(uint8_t*)0x7fff001fef94 = v9577;
    *(uint8_t*)0x7fff001fef93 = v9578;
    *(uint8_t*)0x7fff001fef92 = v9579;
    *(uint8_t*)0x7fff001fef91 = v9580;
    *(uint8_t*)0x7fff001fef8f = v2214;
    *(uint8_t*)0x7fff001fef8e = v2215;
    *(uint8_t*)0x7fff001fef8d = v2216;
    *(uint8_t*)0x7fff001fef8c = v2217;
    *(uint8_t*)0x7fff001fef8b = v2218;
    *(uint8_t*)0x7fff001fef8a = v2219;
    *(uint8_t*)0x7fff001fef89 = v2220;
    *(uint128_t*)0x7fff001fef88 = v10424;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t708;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef67 = v2184;
    *(uint8_t*)0x7fff001fef66 = v2185;
    *(uint8_t*)0x7fff001fef65 = v2186;
    *(uint8_t*)0x7fff001fef64 = v2187;
    *(uint8_t*)0x7fff001fef63 = v2188;
    *(uint8_t*)0x7fff001fef62 = v2189;
    *(uint8_t*)0x7fff001fef61 = v2190;
    *(uint8_t*)0x7fff001fef5f = v9563;
    *(uint8_t*)0x7fff001fef5e = v9564;
    *(uint8_t*)0x7fff001fef5d = v9565;
    *(uint8_t*)0x7fff001fef5c = v9566;
    *(uint8_t*)0x7fff001fef5b = v9567;
    *(uint8_t*)0x7fff001fef5a = v9568;
    *(uint8_t*)0x7fff001fef59 = v9569;
    *(uint128_t*)0x7fff001fef58 = v10515;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t709;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef57 = v9530;
    *(uint8_t*)0x7fff001fef56 = v9531;
    *(uint8_t*)0x7fff001fef55 = v9532;
    *(uint8_t*)0x7fff001fef54 = v9533;
    *(uint8_t*)0x7fff001fef53 = v9534;
    *(uint8_t*)0x7fff001fef52 = v9535;
    *(uint8_t*)0x7fff001fef51 = v9536;
    *(uint8_t*)0x7fff001fef4f = v2135;
    *(uint8_t*)0x7fff001fef4e = v2136;
    *(uint8_t*)0x7fff001fef4d = v2137;
    *(uint8_t*)0x7fff001fef4c = v2138;
    *(uint8_t*)0x7fff001fef4b = v2139;
    *(uint8_t*)0x7fff001fef4a = v2140;
    *(uint8_t*)0x7fff001fef49 = v2141;
    *(uint128_t*)0x7fff001fef48 = v10546;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t710;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef47 = v2143;
    *(uint8_t*)0x7fff001fef46 = v2144;
    *(uint8_t*)0x7fff001fef45 = v2145;
    *(uint8_t*)0x7fff001fef44 = v2146;
    *(uint8_t*)0x7fff001fef43 = v2147;
    *(uint8_t*)0x7fff001fef42 = v2148;
    *(uint8_t*)0x7fff001fef41 = v2149;
    *(uint8_t*)0x7fff001fef3f = v2124;
    *(uint8_t*)0x7fff001fef3e = v2125;
    *(uint8_t*)0x7fff001fef3d = v2126;
    *(uint8_t*)0x7fff001fef3c = v2127;
    *(uint8_t*)0x7fff001fef3b = v2128;
    *(uint8_t*)0x7fff001fef3a = v2129;
    *(uint8_t*)0x7fff001fef39 = v2130;
    *(uint128_t*)0x7fff001fef38 = v10577;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint128_t*)0x7fff001fef28 = 0x0;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t711;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef17 = v6603;
    *(uint8_t*)0x7fff001fef16 = v6604;
    *(uint8_t*)0x7fff001fef15 = v6605;
    *(uint8_t*)0x7fff001fef14 = v6606;
    *(uint8_t*)0x7fff001fef13 = v6607;
    *(uint8_t*)0x7fff001fef12 = v6608;
    *(uint8_t*)0x7fff001fef11 = v6609;
    *(uint8_t*)0x7fff001fef10 = v6610;
    *(uint8_t*)0x7fff001fef0f = v9519;
    *(uint8_t*)0x7fff001fef0e = v9520;
    *(uint8_t*)0x7fff001fef0d = v9521;
    *(uint8_t*)0x7fff001fef0c = v9522;
    *(uint8_t*)0x7fff001fef0b = v9523;
    *(uint8_t*)0x7fff001fef0a = v9524;
    *(uint8_t*)0x7fff001fef09 = v9525;
    *(uint128_t*)0x7fff001fef08 = v10668;

    // 0x14190f743: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fef0f = t712;
    *(uint8_t*)0x7fff001fef0e = t713;
    *(uint8_t*)0x7fff001fef0d = t714;
    *(uint8_t*)0x7fff001fef0c = t715;
    *(uint8_t*)0x7fff001fef0b = t716;
    *(uint8_t*)0x7fff001fef0a = t717;
    *(uint8_t*)0x7fff001fef09 = t718;
    *(uint64_t*)0x7fff001fef08 = v10723;

    // 0x14190f754: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff0af = t719;
    *(uint8_t*)0x7fff001ff0ae = t720;
    *(uint8_t*)0x7fff001ff0ad = t721;
    *(uint8_t*)0x7fff001ff0ac = t722;
    *(uint8_t*)0x7fff001ff0ab = t723;
    *(uint8_t*)0x7fff001ff0aa = t724;
    *(uint8_t*)0x7fff001ff0a9 = t725;
    *(uint64_t*)0x7fff001ff0a8 = v10744;

    // 0x142a2dce8: push rbp
    *(uint8_t*)0x7fff001feef7 = t726;
    *(uint8_t*)0x7fff001feef6 = t727;
    *(uint8_t*)0x7fff001feef5 = t728;
    *(uint8_t*)0x7fff001feef4 = t729;
    *(uint8_t*)0x7fff001feef3 = t730;
    *(uint8_t*)0x7fff001feef2 = t731;
    *(uint8_t*)0x7fff001feef1 = t732;
    *(uint64_t*)0x7fff001feef0 = v9879;

    // 0x142a2dd10: cmp rsi, rax
    *(bytes<0>*)<sym> = t733;

    // 0x142a2dd24: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001feeb7 = t734;
    *(uint8_t*)0x7fff001feeb6 = t735;
    *(uint8_t*)0x7fff001feeb5 = t736;
    *(uint8_t*)0x7fff001feeb4 = t737;
    *(uint8_t*)0x7fff001feeb3 = t738;
    *(uint8_t*)0x7fff001feeb2 = t739;
    *(uint8_t*)0x7fff001feeb1 = t740;
    *(uint64_t*)0x7fff001feeb0 = v10807;

    // 0x142a2dd5c: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001feed7 = t741;
    *(uint8_t*)0x7fff001feed6 = t742;
    *(uint8_t*)0x7fff001feed5 = t743;
    *(uint8_t*)0x7fff001feed4 = t744;
    *(uint8_t*)0x7fff001feed3 = t745;
    *(uint8_t*)0x7fff001feed2 = t746;
    *(uint8_t*)0x7fff001feed1 = t747;
    *(uint64_t*)0x7fff001feed0 = v10887;

    // 0x142a2dd7d: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001feec7 = t748;
    *(uint8_t*)0x7fff001feec6 = t749;
    *(uint8_t*)0x7fff001feec5 = t750;
    *(uint8_t*)0x7fff001feec4 = t751;
    *(uint8_t*)0x7fff001feec3 = t752;
    *(uint8_t*)0x7fff001feec2 = t753;
    *(uint8_t*)0x7fff001feec1 = t754;
    *(uint64_t*)0x7fff001feec0 = v10925;

    // 0x142a2dd9e: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001feedf = t755;
    *(uint8_t*)0x7fff001feede = t756;
    *(uint8_t*)0x7fff001feedd = t757;
    *(uint8_t*)0x7fff001feedc = t758;
    *(uint8_t*)0x7fff001feedb = t759;
    *(uint8_t*)0x7fff001feeda = t760;
    *(uint8_t*)0x7fff001feed9 = t761;
    *(uint64_t*)0x7fff001feed8 = v10963;

    // 0x142a2dddc: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001feecf = t762;
    *(uint8_t*)0x7fff001feece = t763;
    *(uint8_t*)0x7fff001feecd = t764;
    *(uint8_t*)0x7fff001feecc = t765;
    *(uint8_t*)0x7fff001feecb = t766;
    *(uint8_t*)0x7fff001feeca = t767;
    *(uint8_t*)0x7fff001feec9 = t768;
    *(uint64_t*)0x7fff001feec8 = v11028;

    // 0x142a2ddfd: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001feee7 = t769;
    *(uint8_t*)0x7fff001feee6 = t770;
    *(uint8_t*)0x7fff001feee5 = t771;
    *(uint8_t*)0x7fff001feee4 = t772;
    *(uint8_t*)0x7fff001feee3 = t773;
    *(uint8_t*)0x7fff001feee2 = t774;
    *(uint8_t*)0x7fff001feee1 = t775;
    *(uint64_t*)0x7fff001feee0 = v11066;

    // 0x142a2de1e: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001feeef = t776;
    *(uint8_t*)0x7fff001feeee = t777;
    *(uint8_t*)0x7fff001feeed = t778;
    *(uint8_t*)0x7fff001feeec = t779;
    *(uint8_t*)0x7fff001feeeb = t780;
    *(uint8_t*)0x7fff001feeea = t781;
    *(uint8_t*)0x7fff001feee9 = t782;
    *(uint64_t*)0x7fff001feee8 = v11104;

    // 0x142a2de3f: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001feebf = t783;
    *(uint8_t*)0x7fff001feebe = t784;
    *(uint8_t*)0x7fff001feebd = t785;
    *(uint8_t*)0x7fff001feebc = t786;
    *(uint8_t*)0x7fff001feebb = t787;
    *(uint8_t*)0x7fff001feeba = t788;
    *(uint8_t*)0x7fff001feeb9 = t789;
    *(uint64_t*)0x7fff001feeb8 = v11142;

    // 0x142a2df15: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v11247;

    // 0x142a2df58: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint64_t*)0x7fff001feea0 = v10826;

    // 0x142a2df68: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001feec7 = t790;
    *(uint8_t*)0x7fff001feec6 = t791;
    *(uint8_t*)0x7fff001feec5 = t792;
    *(uint8_t*)0x7fff001feec4 = t793;
    *(uint8_t*)0x7fff001feec3 = t794;
    *(uint8_t*)0x7fff001feec2 = t795;
    *(uint8_t*)0x7fff001feec1 = t796;
    *(uint64_t*)0x7fff001feec0 = v11477;

    // 0x142a2df74: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001feedf = t797;
    *(uint8_t*)0x7fff001feede = t798;
    *(uint8_t*)0x7fff001feedd = t799;
    *(uint8_t*)0x7fff001feedc = t800;
    *(uint8_t*)0x7fff001feedb = t801;
    *(uint8_t*)0x7fff001feeda = t802;
    *(uint8_t*)0x7fff001feed9 = t803;
    *(uint64_t*)0x7fff001feed8 = v11494;

    // 0x142a2df7c: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001fee9f = t804;
    *(uint8_t*)0x7fff001fee9e = t805;
    *(uint8_t*)0x7fff001fee9d = t806;
    *(uint8_t*)0x7fff001fee9c = t807;
    *(uint8_t*)0x7fff001fee9b = t808;
    *(uint8_t*)0x7fff001fee9a = t809;
    *(uint8_t*)0x7fff001fee99 = t810;
    *(uint64_t*)0x7fff001fee98 = v11509;

    // 0x142a2df90: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001feee7 = t811;
    *(uint8_t*)0x7fff001feee6 = t812;
    *(uint8_t*)0x7fff001feee5 = t813;
    *(uint8_t*)0x7fff001feee4 = t814;
    *(uint8_t*)0x7fff001feee3 = t815;
    *(uint8_t*)0x7fff001feee2 = t816;
    *(uint8_t*)0x7fff001feee1 = t817;
    *(uint64_t*)0x7fff001feee0 = v11532;

    // 0x142a2df9c: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001feeef = t818;
    *(uint8_t*)0x7fff001feeee = t819;
    *(uint8_t*)0x7fff001feeed = t820;
    *(uint8_t*)0x7fff001feeec = t821;
    *(uint8_t*)0x7fff001feeeb = t822;
    *(uint8_t*)0x7fff001feeea = t823;
    *(uint8_t*)0x7fff001feee9 = t824;
    *(uint64_t*)0x7fff001feee8 = v11549;

    // 0x142a2dfa8: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001feebf = t825;
    *(uint8_t*)0x7fff001feebe = t826;
    *(uint8_t*)0x7fff001feebd = t827;
    *(uint8_t*)0x7fff001feebc = t828;
    *(uint8_t*)0x7fff001feebb = t829;
    *(uint8_t*)0x7fff001feeba = t830;
    *(uint8_t*)0x7fff001feeb9 = t831;
    *(uint64_t*)0x7fff001feeb8 = v11566;

    // 0x142a2dfb0: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fee97 = t832;
    *(uint8_t*)0x7fff001fee96 = t833;
    *(uint8_t*)0x7fff001fee95 = t834;
    *(uint8_t*)0x7fff001fee94 = t835;
    *(uint8_t*)0x7fff001fee93 = t836;
    *(uint8_t*)0x7fff001fee92 = t837;
    *(uint8_t*)0x7fff001fee91 = t838;
    *(uint64_t*)0x7fff001fee90 = v11581;

    // 0x142a2dfe5: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fee8f = t839;
    *(uint8_t*)0x7fff001fee8e = t840;
    *(uint8_t*)0x7fff001fee8d = t841;
    *(uint8_t*)0x7fff001fee8c = t842;
    *(uint8_t*)0x7fff001fee8b = t843;
    *(uint8_t*)0x7fff001fee8a = t844;
    *(uint8_t*)0x7fff001fee89 = t845;
    *(uint64_t*)0x7fff001fee88 = v11652;

    // 0x142a2dfee: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fee87 = t846;
    *(uint8_t*)0x7fff001fee86 = t847;
    *(uint8_t*)0x7fff001fee85 = t848;
    *(uint8_t*)0x7fff001fee84 = t849;
    *(uint8_t*)0x7fff001fee83 = t850;
    *(uint8_t*)0x7fff001fee82 = t851;
    *(uint8_t*)0x7fff001fee81 = t852;
    *(uint64_t*)0x7fff001fee80 = v11665;

    // 0x142a2dff7: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fee7f = t853;
    *(uint8_t*)0x7fff001fee7e = t854;
    *(uint8_t*)0x7fff001fee7d = t855;
    *(uint8_t*)0x7fff001fee7c = t856;
    *(uint8_t*)0x7fff001fee7b = t857;
    *(uint8_t*)0x7fff001fee7a = t858;
    *(uint8_t*)0x7fff001fee79 = t859;
    *(uint64_t*)0x7fff001fee78 = v11678;

    // 0x142a2e00b: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x1;
    *(uint8_t*)0x7fff001feecb = 0x40;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x3d;
    *(uint64_t*)0x7fff001feec8 = v11693;

    // 0x142a2e017: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fee77 = t860;
    *(uint8_t*)0x7fff001fee76 = t861;
    *(uint8_t*)0x7fff001fee75 = t862;
    *(uint8_t*)0x7fff001fee74 = t863;
    *(uint8_t*)0x7fff001fee73 = t864;
    *(uint8_t*)0x7fff001fee72 = t865;
    *(uint8_t*)0x7fff001fee71 = t866;
    *(uint64_t*)0x7fff001fee70 = v11706;

    // 0x142a2e023: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fee6f = t867;
    *(uint8_t*)0x7fff001fee6e = t868;
    *(uint8_t*)0x7fff001fee6d = t869;
    *(uint8_t*)0x7fff001fee6c = t870;
    *(uint8_t*)0x7fff001fee6b = t871;
    *(uint8_t*)0x7fff001fee6a = t872;
    *(uint8_t*)0x7fff001fee69 = t873;
    *(uint64_t*)0x7fff001fee68 = v11719;

    // 0x142a2e032: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001fee67 = t874;
    *(uint8_t*)0x7fff001fee66 = t875;
    *(uint8_t*)0x7fff001fee65 = t876;
    *(uint8_t*)0x7fff001fee64 = t877;
    *(uint8_t*)0x7fff001fee63 = t878;
    *(uint8_t*)0x7fff001fee62 = t879;
    *(uint8_t*)0x7fff001fee61 = t880;
    *(uint64_t*)0x7fff001fee60 = v11732;

    // 0x142a2e041: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fee5f = t881;
    *(uint8_t*)0x7fff001fee5e = t882;
    *(uint8_t*)0x7fff001fee5d = t883;
    *(uint8_t*)0x7fff001fee5c = t884;
    *(uint8_t*)0x7fff001fee5b = t885;
    *(uint8_t*)0x7fff001fee5a = t886;
    *(uint8_t*)0x7fff001fee59 = t887;
    *(uint64_t*)0x7fff001fee58 = v11745;

    // 0x142a2e050: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fee57 = t888;
    *(uint8_t*)0x7fff001fee56 = t889;
    *(uint8_t*)0x7fff001fee55 = t890;
    *(uint8_t*)0x7fff001fee54 = t891;
    *(uint8_t*)0x7fff001fee53 = t892;
    *(uint8_t*)0x7fff001fee52 = t893;
    *(uint8_t*)0x7fff001fee51 = t894;
    *(uint64_t*)0x7fff001fee50 = v11758;

    // 0x142a2e062: mov qword ptr [r15 + r14], rax
    *(uint8_t*)0x7fff001fee47 = t895;
    *(uint8_t*)0x7fff001fee46 = t896;
    *(uint8_t*)0x7fff001fee45 = t897;
    *(uint8_t*)0x7fff001fee44 = t898;
    *(uint8_t*)0x7fff001fee43 = t899;
    *(uint8_t*)0x7fff001fee42 = t900;
    *(uint8_t*)0x7fff001fee41 = t901;
    *(uint64_t*)0x7fff001fee40 = v11773;

    // 0x142a2e07d: cmp r9, rax
    *(bytes<0>*)<sym> = 0x8d25ba8f5a31a6d;

    // 0x142a2e0f3: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001feeaf = t902;
    *(uint8_t*)0x7fff001feeae = t903;
    *(uint8_t*)0x7fff001feead = t904;
    *(uint8_t*)0x7fff001feeac = t905;
    *(uint8_t*)0x7fff001feeab = t906;
    *(uint8_t*)0x7fff001feeaa = t907;
    *(uint8_t*)0x7fff001feea9 = t908;
    *(uint64_t*)0x7fff001feea8 = v11691;

    // 0x142a2e176: mov ebx, edx
    *(bytes<0>*)<sym> = t909;

    // 0x142a2e188: movzx edi, bl
    *(bytes<0>*)<sym> = t910;
    *(bytes<0>*)<sym> = t911;

    // 0x142a2e18f: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001feed7 = t912;
    *(uint8_t*)0x7fff001feed6 = t913;
    *(uint8_t*)0x7fff001feed5 = t914;
    *(uint8_t*)0x7fff001feed4 = t915;
    *(uint8_t*)0x7fff001feed3 = t916;
    *(uint8_t*)0x7fff001feed2 = t917;
    *(uint8_t*)0x7fff001feed1 = t918;
    *(uint64_t*)0x7fff001feed0 = v12130;

    // 0x142a2e1b1: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001feedf = t919;
    *(uint8_t*)0x7fff001feede = t920;
    *(uint8_t*)0x7fff001feedd = t921;
    *(uint8_t*)0x7fff001feedc = t922;
    *(uint8_t*)0x7fff001feedb = t923;
    *(uint8_t*)0x7fff001feeda = t924;
    *(uint8_t*)0x7fff001feed9 = t925;
    *(uint64_t*)0x7fff001feed8 = v12164;

    // 0x142a2e1d9: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001feee7 = t926;
    *(uint8_t*)0x7fff001feee6 = t927;
    *(uint8_t*)0x7fff001feee5 = t928;
    *(uint8_t*)0x7fff001feee4 = t929;
    *(uint8_t*)0x7fff001feee3 = t930;
    *(uint8_t*)0x7fff001feee2 = t931;
    *(uint8_t*)0x7fff001feee1 = t932;
    *(uint64_t*)0x7fff001feee0 = v12193;

    // 0x142a2e1e5: and eax, edx
    *(bytes<0>*)<sym> = t933;

    // 0x142a2e1e7: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001feeef = t934;
    *(uint8_t*)0x7fff001feeee = t935;
    *(uint8_t*)0x7fff001feeed = t936;
    *(uint8_t*)0x7fff001feeec = t937;
    *(uint8_t*)0x7fff001feeeb = t938;
    *(uint8_t*)0x7fff001feeea = t939;
    *(uint8_t*)0x7fff001feee9 = t940;
    *(uint64_t*)0x7fff001feee8 = v12211;

    // 0x142a2e27c: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fef0f = t941;
    *(uint8_t*)0x7fff001fef0e = t942;
    *(uint8_t*)0x7fff001fef0d = t943;
    *(uint8_t*)0x7fff001fef0c = t944;
    *(uint8_t*)0x7fff001fef0b = t945;
    *(uint8_t*)0x7fff001fef0a = t946;
    *(uint8_t*)0x7fff001fef09 = t947;
    *(uint64_t*)0x7fff001fef08 = v12386;

    // 0x142a2e280: mov qword ptr [r12 + 0x48], r9
    *(uint8_t*)0x7fff001fef57 = t948;
    *(uint8_t*)0x7fff001fef56 = t949;
    *(uint8_t*)0x7fff001fef55 = t950;
    *(uint8_t*)0x7fff001fef54 = t951;
    *(uint8_t*)0x7fff001fef53 = t952;
    *(uint8_t*)0x7fff001fef52 = t953;
    *(uint8_t*)0x7fff001fef51 = t954;
    *(uint64_t*)0x7fff001fef50 = v12408;

    // 0x142a2e293: mov qword ptr [r12 + 0x50], r11
    *(uint8_t*)0x7fff001fef5f = t955;
    *(uint8_t*)0x7fff001fef5e = t956;
    *(uint8_t*)0x7fff001fef5d = t957;
    *(uint8_t*)0x7fff001fef5c = t958;
    *(uint8_t*)0x7fff001fef5b = t959;
    *(uint8_t*)0x7fff001fef5a = t960;
    *(uint8_t*)0x7fff001fef59 = t961;
    *(uint64_t*)0x7fff001fef58 = v12452;

    // 0x142a2e298: mov qword ptr [r12 + 0x88], rbx
    *(uint8_t*)0x7fff001fef97 = t962;
    *(uint8_t*)0x7fff001fef96 = t963;
    *(uint8_t*)0x7fff001fef95 = t964;
    *(uint8_t*)0x7fff001fef94 = t965;
    *(uint8_t*)0x7fff001fef93 = t966;
    *(uint8_t*)0x7fff001fef92 = t967;
    *(uint8_t*)0x7fff001fef91 = t968;
    *(uint64_t*)0x7fff001fef90 = v12250;

    // 0x142a2e2ae: mov qword ptr [r12 + 0xf8], r14
    *(uint8_t*)0x7fff001ff007 = t969;
    *(uint8_t*)0x7fff001ff006 = t970;
    *(uint8_t*)0x7fff001ff005 = t971;
    *(uint8_t*)0x7fff001ff004 = t972;
    *(uint8_t*)0x7fff001ff003 = t973;
    *(uint8_t*)0x7fff001ff002 = t974;
    *(uint8_t*)0x7fff001ff001 = t975;
    *(uint64_t*)0x7fff001ff000 = v12496;

    // 0x142a2e2ce: mov qword ptr [r12 + 0x100], rsi
    *(uint8_t*)0x7fff001ff00f = t976;
    *(uint8_t*)0x7fff001ff00e = t977;
    *(uint8_t*)0x7fff001ff00d = t978;
    *(uint8_t*)0x7fff001ff00c = t979;
    *(uint8_t*)0x7fff001ff00b = t980;
    *(uint8_t*)0x7fff001ff00a = t981;
    *(uint8_t*)0x7fff001ff009 = t982;
    *(uint64_t*)0x7fff001ff008 = v12531;

    // 0x142a2e2e7: mov qword ptr [r12 + 0x120], r15
    *(uint8_t*)0x7fff001ff02f = t983;
    *(uint8_t*)0x7fff001ff02e = t984;
    *(uint8_t*)0x7fff001ff02d = t985;
    *(uint8_t*)0x7fff001ff02c = t986;
    *(uint8_t*)0x7fff001ff02b = t987;
    *(uint8_t*)0x7fff001ff02a = t988;
    *(uint8_t*)0x7fff001ff029 = t989;
    *(uint64_t*)0x7fff001ff028 = v12564;

    // 0x142a2e300: mov qword ptr [r12 + 0x150], r13
    *(uint8_t*)0x7fff001ff05f = t990;
    *(uint8_t*)0x7fff001ff05e = t991;
    *(uint8_t*)0x7fff001ff05d = t992;
    *(uint8_t*)0x7fff001ff05c = t993;
    *(uint8_t*)0x7fff001ff05b = t994;
    *(uint8_t*)0x7fff001ff05a = t995;
    *(uint8_t*)0x7fff001ff059 = t996;
    *(uint64_t*)0x7fff001ff058 = v12597;

    // 0x142a2e31d: mov qword ptr [r12 + 0x158], rsi
    *(uint8_t*)0x7fff001ff067 = t997;
    *(uint8_t*)0x7fff001ff066 = t998;
    *(uint8_t*)0x7fff001ff065 = t999;
    *(uint8_t*)0x7fff001ff064 = t1000;
    *(uint8_t*)0x7fff001ff063 = t1001;
    *(uint8_t*)0x7fff001ff062 = t1002;
    *(uint8_t*)0x7fff001ff061 = t1003;
    *(uint64_t*)0x7fff001ff060 = v12632;

    // 0x142a2e329: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001ff0a7 = t1004;
    *(uint8_t*)0x7fff001ff0a6 = t1005;
    *(uint8_t*)0x7fff001ff0a5 = t1006;
    *(uint8_t*)0x7fff001ff0a4 = t1007;
    *(uint8_t*)0x7fff001ff0a3 = t1008;
    *(uint8_t*)0x7fff001ff0a2 = t1009;
    *(uint8_t*)0x7fff001ff0a1 = t1010;
    *(uint64_t*)0x7fff001ff0a0 = v12651;

    // 0x142a2e34c: mov qword ptr [r12 + 0x1a0], rsi
    *(uint8_t*)0x7fff001ff0af = t1011;
    *(uint8_t*)0x7fff001ff0ae = t1012;
    *(uint8_t*)0x7fff001ff0ad = t1013;
    *(uint8_t*)0x7fff001ff0ac = t1014;
    *(uint8_t*)0x7fff001ff0ab = t1015;
    *(uint8_t*)0x7fff001ff0aa = t1016;
    *(uint8_t*)0x7fff001ff0a9 = t1017;
    *(uint64_t*)0x7fff001ff0a8 = v12675;

    // 0x142a2e36f: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001ff0b7 = t1018;
    *(uint8_t*)0x7fff001ff0b6 = t1019;
    *(uint8_t*)0x7fff001ff0b5 = t1020;
    *(uint8_t*)0x7fff001ff0b4 = t1021;
    *(uint8_t*)0x7fff001ff0b3 = t1022;
    *(uint8_t*)0x7fff001ff0b2 = t1023;
    *(uint8_t*)0x7fff001ff0b1 = t1024;
    *(uint64_t*)0x7fff001ff0b0 = v12718;

    // 0x1403a2c4c: call 0x14038d18e
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x3a;
    *(uint8_t*)0x7fff001fef01 = 0x2c;
    *(uint64_t*)0x7fff001fef00 = 0x1403a2c51;
```
