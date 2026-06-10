# test.py

import mujoco
import mujoco.viewer

xml = """
<mujoco>
  <worldbody>
    <light pos="0 0 3"/>
    <body pos="0 0 1">
      <joint type="free"/>
      <geom type="box" size="0.1 0.1 0.1"/>
    </body>
  </worldbody>
</mujoco>
"""

model = mujoco.MjModel.from_xml_string(xml)
data = mujoco.MjData(model)

mujoco.viewer.launch(model, data)

# https://prod.liveshare.vsengsaas.visualstudio.com/join?E1B2108F6E35BCD46E0BB3E0AB3E8C6E5861