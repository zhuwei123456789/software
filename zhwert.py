# 
# Modified by Heath Zhuwei
# QQ271827955
#
import os
from matplotlib import pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg,NavigationToolbar2Tk
from tkinter import Tk,Toplevel,Frame,Button,Label,filedialog,messagebox,Entry
import pygimli as pg
import numpy as np
from scipy.interpolate import interp1d
from pygimli.physics import ert
from tkinter import ttk  

class ResTomo(Tk):
    
    def __init__(self):
        
        super().__init__()
        
        self.geometry("565x260+10+10")
        
        self.title('高密度电法层析成像')

        frame_toolbar = Frame(self)
        frame_toolbar.grid(row=0,column=0,sticky="EW")             
    
        bt = Button(frame_toolbar, text = "Panels", command = self.createPanels)
        bt.grid(row = 0, column = 1, sticky="W")     
        
        bt = Button(frame_toolbar, text = "Load", command = self.loadPick)
        bt.grid(row = 0, column = 2, sticky="W")

        bt = Button(frame_toolbar, text = "Mesh", command = self.createMesh)
        bt.grid(row = 0, column = 3, sticky="W")
 
        bt = Button(frame_toolbar, text = "Invert", command = self.runTomography)
        bt.grid(row = 0, column = 4, sticky="W")
 
        bt = Button(frame_toolbar, text = "ReDraw", command = self.reDraw)
        bt.grid(row = 0, column = 5, sticky="W")
        
        bt = Button(frame_toolbar, text = "Zoom", command = self.zoomplus)
        bt.grid(row = 0, column = 6, sticky="W")
        
        bt = Button(frame_toolbar, text = "ShowFit", command = self.showFit)
        bt.grid(row = 0, column = 7, sticky="W")
        
        bt = Button(frame_toolbar, text = "ConvertFormat", command = self.ConvertFormat)
        bt.grid(row = 0, column = 8, sticky="W")
        
        self.lb = Label(frame_toolbar, text = 'ATCDI ERT', font=('Times New Roman', 70), width=10, height=2)
        self.lb.grid(row = 1, column = 1, columnspan=8)
     
        self.protocol("WM_DELETE_WINDOW", self.kill)
        
   

        
    def ConvertFormat(self):
        
        
        def infileSelect():
            
            infile = filedialog.askopenfilename(title='Open', initialdir = "./")
                                                  
            self.zhw_en1.insert(0, infile)    
            

        def oufileselect():
            
            oufile = filedialog.askopenfilename(title='Open', initialdir = "./")                                                 
            
            self.zhw_en2.insert(0, oufile) 
            
        
        def runConvert():           
                      
            infile = self.zhw_en1.get()
            
            oufile = self.zhw_en2.get()            
            
            xa=list()
            da=list()
            na=list()
            ra=list()
            xl=list()
            yl=list()

            with open(infile, 'r') as file:   
                
            
                print(file.readline().strip())  
    
                mdx   = float( file.readline() )    
                print('mindx=',mdx)
    
                ztype =   int( file.readline() )     
                print('apparatus=',ztype)
    
                lines =   int( file.readline() )    
                print('lines=',lines)
    
                print(file.readline().strip())
    
                print(file.readline().strip())
#-----------------------------------------------------------------------------#
#-----------------------------------------------------------------------------#    
#-----------------------------------------------------------------------------#    
#-----------------------------------------------------------------------------#    
#-----------------------------------------------------------------------------#    
                if ztype == 1:
                    
                    print( 'ztype == 1, wenner-alpha' )

                    for i in range(lines):    
                        
                        x,dx,r = file.readline().split()
                        
                        print(i,x,dx,r)
                        
                        xa.append(float(x) )   #  center position                  
                        da.append(float(dx))   #  center position            
                        ra.append(float(r) )   #  rhoa 
        
                    #elevation data
                    dims, nums = file.readline().split()
                                        
                    print(dims, nums)
    
                    for i in range( int( nums ) ):      
                        
                        xs, ys = file.readline().split()    
                                    
                        print(i,xs, ys)
                        
                        xl.append( float(xs) )        
                        yl.append( float(ys) )
                    
                        
                    #convert format
                    xaa = np.array(xa)
                    daa = np.array(da)    
                    raa = np.array(ra)
                    a   = np.zeros(lines)    
                    b   = np.zeros(lines)    
                    m   = np.zeros(lines)    
                    n   = np.zeros(lines)


                    #convert
                    print( 'wenner-alpha：#a     m     n     b' )
                    
                    for i in range(lines):
                        a[i] = round( (xaa[i] - 3 * daa[i]/2) * 100 ) / 100
                        b[i] = round( (xaa[i] + 3 * daa[i]/2) * 100 ) / 100        
                        m[i] = round( (xaa[i] - 1 * daa[i]/2) * 100 ) / 100        
                        n[i] = round( (xaa[i] + 1 * daa[i]/2) * 100 ) / 100
#-----------------------------------------------------------------------------#
#-----------------------------------------------------------------------------#    
#-----------------------------------------------------------------------------#    
#-----------------------------------------------------------------------------#    
#-----------------------------------------------------------------------------#    
                if ztype == 4:
                    
                    print( 'ztype== 4, dipole-dipole')

                    for i in range(lines):   
                        
                        x,dx,r = file.readline().split()
                                                
                        print(i,x,dx,r)
                        
                        xa.append(float(x) )   #  center position                  
                        da.append(float(dx))   #  center position            
                        ra.append(float(r) )   #  rhoa 
                        
                        
                    #elevation data
                    dims, nums = file.readline().split()
                                        
                    print(dims, nums)
    
                    for i in range( int( nums ) ):  
                        
                        xs, ys = file.readline().split()   
                        
                        print(i,xs, ys)
                        
                        xl.append( float(xs) )        
                        yl.append( float(ys) )
                    
                    
                    #convert format
                    xaa = np.array(xa)
                    daa = np.array(da)    
                    raa = np.array(ra)
                    a   = np.zeros(lines)    
                    b   = np.zeros(lines)    
                    m   = np.zeros(lines)    
                    n   = np.zeros(lines)


                    print('dipole-dipole: a  -  b        m  - n')
            
                    for i in range(lines):
        
                        a[i] = round( (xaa[i] - 1 * daa[i]/2 - 1 * mdx) * 100 ) / 100        
                        b[i] = round( (xaa[i] - 1 * daa[i]/2          ) * 100 ) / 100        
                        m[i] = round( (xaa[i] + 1 * daa[i]/2          ) * 100 ) / 100        
                        n[i] = round( (xaa[i] + 1 * daa[i]/2 + 1 * mdx) * 100 ) / 100
#-----------------------------------------------------------------------------#
#-----------------------------------------------------------------------------#    
#-----------------------------------------------------------------------------#    
#-----------------------------------------------------------------------------#    
#-----------------------------------------------------------------------------#    
                if ztype == 7:
                    
                    print( 'ztype == 7: silun')
      
                    for i in range(lines): 
                        
                        x,dx,n,r = file.readline().split()
                        
                        print(i,x,dx,n,r)
                        
                        xa.append(float(x) )                    
                        da.append(float(dx))   
                        na.append(float(n) )   
                        ra.append(float(r) )
                        
                        
                    #elevation data
                    dims, nums = file.readline().split()
                                        
                    print(dims, nums)

                    
                    for i in range( int( nums ) ):   
                                       
                        xs, ys = file.readline().split() 
                        
                        print(i,xs, ys)
                        
                        xl.append( float(xs) )        
                        yl.append( float(ys) ) 
                        
                    #              
                    xaa = np.array(xa)
                    daa = np.array(da)  
                    naa = np.array(na)
                    raa = np.array(ra)
                    a   = np.zeros(lines)    
                    b   = np.zeros(lines)    
                    m   = np.zeros(lines)    
                    n   = np.zeros(lines)
                        
                    print('silun:  a     m    n     b')
                    
                    for i in range(lines):   
                         
                        a[i] = round( (xaa[i] - 1 * daa[i]/2 - naa[i]*daa[i] ) * 100 ) / 100  
                        b[i] = round( (xaa[i] + 1 * daa[i]/2 + naa[i]*daa[i] ) * 100 ) / 100        
                        m[i] = round( (xaa[i] - 1 * daa[i]/2                 ) * 100 ) / 100        
                        n[i] = round( (xaa[i] + 1 * daa[i]/2                 ) * 100 ) / 100                
#-----------------------------------------------------------------------------#
#-----------------------------------------------------------------------------#    
#-----------------------------------------------------------------------------#    
#-----------------------------------------------------------------------------#    
#-----------------------------------------------------------------------------#    
            #利用字典删除重复的       
            dict_position=dict()        

            abmn = np.zeros(4*lines)

            for i in range(lines):    
                
                abmn[i+0*lines] = a[i]
                abmn[i+1*lines] = b[i]  
                abmn[i+2*lines] = m[i]  
                abmn[i+3*lines] = n[i]  
            #排序
            abmnst = np.sort(abmn)

            for i in range(4*lines):
                #排序的字典，键值相同
                dict_position[f"{abmnst[i]}"]=f"{abmnst[i]}"

            #编号
            i = 1
            for key in dict_position:  

                dict_position[f"{key}"] = f"{i}"    
                
                i=i+1

            #坐标转换为编号
            ai=list()
            bi=list()
            mi=list()
            ni=list()
            
            #此处可能有发生错误风险，待验证
            for i in range(lines):
                
                ai.append(dict_position[f"{a[i]}"])
                bi.append(dict_position[f"{b[i]}"])
                mi.append(dict_position[f"{m[i]}"])
                ni.append(dict_position[f"{n[i]}"])
    
            #地形插值
            xln = np.array(xl)   
            yln = np.array(yl)       
            finterp = interp1d(xln, yln, kind = 'linear')        
            dlen = len(dict_position)
            xinterp = np.zeros(dlen)   
     
            i = 0
            for key in dict_position:  

                xinterp[i] = float(key)    
                
                i=i+1

            yinterp = finterp(xinterp) 
#-----------------------------------------------------------------------------#
#-----------------------------------------------------------------------------#    
#-----------------------------------------------------------------------------#    
#-----------------------------------------------------------------------------#    
#-----------------------------------------------------------------------------#    
            #output
            with open(oufile, 'w') as file:  
                
                file.write('# This file is converted from:'+infile+'\n')  
                
                file.write(f"{dlen}"+' # Number of sensors\n')  
                
                file.write('#x y\n')  

                for i in range(dlen):  
                
                    file.write(f"{xinterp[i]}"+'   '+f"{yinterp[i]}"+'\n')

                file.write(f"{lines}"+' # Number of data\n')  
                
                file.write('#a	b	m	n	rhoa\n')  

                for i in range(lines):  
        
                    file.write(f"{ai[i]}"+'   '+f"{bi[i]}"+'   '+f"{mi[i]}"+'   '+f"{ni[i]}"+'   '+f"{raa[i]}"+'\n')
          
            messagebox.askyesno("Tips", "conversion finish")            
            
#-----------------------------------------------------------------------------#
#-----------------------------------------------------------------------------#    
#-----------------------------------------------------------------------------#    
#-----------------------------------------------------------------------------#    
#-----------------------------------------------------------------------------#     
        convertWindow = Toplevel(self)
        convertWindow.title('FormatConvert')
        convertWindow.configure()
        convertWindow.geometry("800x120+10+400")
        convertWindow.resizable(0,0)       
        convertWindow.wm_transient(self) 
        convertWindow.focus_set()  

        zhw_lb1 = Label(convertWindow,text="InputFile")  
        zhw_lb2 = Label(convertWindow,text="OutputFile") 
        
        zhw_lb1.grid(row=1,column=0,padx=5,pady=5,sticky="W")	
        zhw_lb2.grid(row=2,column=0,padx=5,pady=5,sticky="W")
                
        self.zhw_en1 = Entry(convertWindow,width=90)     
        self.zhw_en2 = Entry(convertWindow,width=90)   
        
        self.zhw_en1.grid(row=1,column=1,padx=5,pady=5,sticky="W")	
        self.zhw_en2.grid(row=2,column=1,padx=5,pady=5,sticky="W")	
	                
        bt1 = Button(convertWindow,text="select", command = infileSelect )  
        bt1.grid(row=1,column=2,padx=5,pady=5,sticky="W")	
        
        bt2 = Button(convertWindow,text="select", command = oufileselect ) 
        bt2.grid(row=2,column=2,padx=5,pady=5,sticky="W")	               
            
        bt3 = Button(convertWindow, text = "runConvert", command = runConvert )
        bt3.grid(row=3, column = 0, columnspan = 3)
    
        convertWindow.tkraise()
        
        
        
        
        
        
   
    def kill(self):

        out = messagebox.askyesno("高密度电法层析成像", "Do you want to close the software?")

        if out: self.destroy(); self.quit()

        
    def createPanels(self):
        
        with open('ert_guisize.txt', 'r') as file:  
            
            file.readline()              
            wid, het, xpos, ypos, dpi = file.readline().split() 
            file.readline()  
            self.colormap = file.readline().split()[0] 
            
            
        self.lb.destroy()
                
        self.figdip=int(dpi)
        
        self.wd=wid
        
        self.ht=het
        
        self.xpos=xpos
        
        self.ypos=ypos
        
        self.figsize_w=int(1.0*int(wid)/self.figdip)
        
        self.figsize_h=int(0.5*int(het)/self.figdip)
                        
        self.geometry(f"{wid}x{int(het)+100}+{self.xpos}+{self.ypos}")  
              

        #创建1个Frame，Frame中放工具栏和画图
        self.frame_plots = Frame(self)
        self.frame_plots.grid(row = 1, column = 0, sticky = "NSWE")

        #创建1个Frame#父亲=frame_plots
        self.frame_data = Frame(self.frame_plots)
        self.frame_data.grid(row = 0, column = 0, sticky = "NSWE")
        
        #尺寸
        self.fig_data = plt.figure(figsize=(self.figsize_w, self.figsize_h), dpi=self.figdip)
        
        self.ax_data = self.fig_data.add_subplot(111)

        self.ax_data.set_title("Apparent Resistivity")
        self.ax_data.set_xlabel("X (m)")        
        self.ax_data.set_ylabel("Layers")  
        self.ax_data.spines['right'].set_visible(True)
        self.ax_data.spines['top'].set_visible(True)
        self.ax_data.yaxis.set_ticks_position('left')
        self.ax_data.xaxis.set_ticks_position('bottom')        
        # fig_data和frame_data绑定，形成画布
        canvas_data = FigureCanvasTkAgg(self.fig_data, self.frame_data)
        canvas_data.draw()
        toolbar_data = NavigationToolbar2Tk(canvas_data, self.frame_data)
        toolbar_data.update()
        canvas_data._tkcanvas.pack(fill='both')

        plt.close()
        ######################################################################################
               
        #创建1个Frame#父亲=frame_plots
        self.frame_tomography = Frame(self.frame_plots)
        self.frame_tomography.grid(row = 1, column = 0, sticky = "NSWE")
        self.fig_tomography = plt.figure(figsize=(self.figsize_w, self.figsize_h), dpi=self.figdip)
        self.ax_tomography = self.fig_tomography.add_subplot(111)

        self.ax_tomography.set_title("Mesh or Resistivity")
        self.ax_tomography.set_xlabel("X (m)")
        self.ax_tomography.set_ylabel("Elevation (m)")   
        self.ax_tomography.spines['right'].set_visible(True)
        self.ax_tomography.spines['top'].set_visible(True)
        self.ax_tomography.yaxis.set_ticks_position('left')
        self.ax_tomography.xaxis.set_ticks_position('bottom')
        canvas_tomography = FigureCanvasTkAgg(self.fig_tomography, self.frame_tomography)
        canvas_tomography.draw()
        toolbar_tomography = NavigationToolbar2Tk(canvas_tomography, self.frame_tomography)
        toolbar_tomography.update()
        canvas_tomography._tkcanvas.pack(fill='both')                    
        
        plt.close()
               
        self.frame_plots.tkraise()
         
        self.initial_dir = "./"
        self.data_pg = []
        self.mgr     = []
        

    def loadPick(self):
        
        #重置data_pg
        self.data_pg = []
        self.mgr     = []
        
        #选择文件
        self.pickFileName = filedialog.askopenfilename(title='Open', initialdir = self.initial_dir)
        
        if self.pickFileName:
            
            print('pickFileName:',self.pickFileName)
            
        else:
            
            return
        
        #end   
               
        self.initial_dir = os.path.dirname(self.pickFileName)
        
        self.pickname = os.path.basename(self.pickFileName)
        
        print(self.pickFileName)
        #获取文件的决定路径
        pickFile = os.path.abspath(self.pickFileName)
        
        #读取文件
        self.data_pg = pg.load(pickFile)   
        
        #range of x and y
        vec=np.array( self.data_pg.sensors() )
        x = [row[0] for row in vec]
        self.x1=min(x)
        self.x2=max(x)
        y = [row[1] for row in vec]
        self.y1=min(y)
        self.y2=max(y)
        
        #曲线清除
        self.fig_data.clf()        
        self.ax_data = self.fig_data.add_subplot(111)
        
        self.data_pg['k'  ] = ert.createGeometricFactors(self.data_pg, numerical=True)

        self.mgr = ert.ERTManager()
        self.mgr.checkData(self.data_pg)
        
        #绘制apparent resistivity
        minR=min(self.data_pg['rhoa'])
        maxR=max(self.data_pg['rhoa'])
        pg.show(self.data_pg, ax = self.ax_data, 
                cMin = minR*1.05, cMax = maxR*0.95, 
                cMap=self.colormap)
      
        self.ax_data.set_title("Apparent Resistivity")
        self.ax_data.set_title(self.pickname)
        self.ax_data.set_xlabel("X (m)")
        self.ax_data.spines['right'].set_visible(True)
        self.ax_data.spines['top'].set_visible(True)
        self.ax_data.yaxis.set_ticks_position('left')
        self.ax_data.xaxis.set_ticks_position('bottom')         

        self.fig_data.canvas.draw()


    def createMesh(self):
        
        def runMesh():
            
            self.tomoMesh = []
            
            self.fig_tomography.clf()
            self.ax_tomography = self.fig_tomography.add_subplot(111)
        
            #创建网格参数
            maxDepth    = float(en1.get())
            paraDX      = float(en2.get())
            MaxCellSize = float(en3.get())
            
            self.thick=maxDepth

            #创建网格
            self.tomoMesh = self.mgr.createMesh(data = self.data_pg,
                                                paraDepth = maxDepth,
                                                paraDX = paraDX,
                                                paraMaxCellSize = MaxCellSize)
            
            #画网格
            pg.show(mesh = self.tomoMesh, ax = self.ax_tomography)
            
            #画地面点
            pg.viewer.mpl.drawSensors(self.ax_tomography, 
                                      self.data_pg.sensorPositions(),
                                      diam=1.0,
                                      color="r")
            
            #
            self.ax_tomography.set_xlabel('X (m)')
            self.ax_tomography.set_ylabel('Elevation (m)')
            self.ax_tomography.set_title('Mesh')       
            
            #
            delta_x = self.x2-self.x1
            expan_x = delta_x  * 0.1
            expan_z = maxDepth * 1.1
            self.ax_tomography.set_xlim(self.x1-expan_x, self.x2+expan_x)
            self.ax_tomography.set_ylim(self.y1-expan_z, self.y2+5)
            
            #
            self.ax_tomography.set_aspect("equal")
            self.ax_tomography.spines['right'].set_visible(True)
            self.ax_tomography.spines['top'].set_visible(True)
            self.ax_tomography.yaxis.set_ticks_position('left')
            self.ax_tomography.xaxis.set_ticks_position('bottom')

            self.fig_tomography.canvas.draw()
    
            plt.close()
            
        #创建网格弹出参数设置界面
        meshWindow = Toplevel(self)
        meshWindow.title('Create Mesh')
        meshWindow.configure()
        meshWindow.geometry("300x140+1100+10")
        meshWindow.resizable(0,0)

        lb1 = Label(meshWindow,text="maxDepth(m)")  
        lb2 = Label(meshWindow,text="paraDX") 
        lb3 = Label(meshWindow,text="MaxCellSize(m2)") 
   
        en1 = Entry(meshWindow)     
        en2 = Entry(meshWindow)   
        en3 = Entry(meshWindow)   

        lb1.grid(row=1,column=0,padx=5,pady=5,sticky="W")	
        lb2.grid(row=2,column=0,padx=5,pady=5,sticky="W")	
        lb3.grid(row=3,column=0,padx=5,pady=5,sticky="W")	
    
        en1.grid(row=1,column=1,padx=5,pady=5,sticky="W")	
        en2.grid(row=2,column=1,padx=5,pady=5,sticky="W")	
        en3.grid(row=3,column=1,padx=5,pady=5,sticky="W")	
        
        #设置默认值    
        en1.insert(0, 50.0)      
        en2.insert(0, 0.25)
        en3.insert(0, 10.0)
    
        #按钮
        bt = Button(meshWindow, text = "createMesh", command = runMesh)
        bt.grid(row = 4, column = 0, rowspan = 2, columnspan = 2)
    
        meshWindow.tkraise()
            
           
    def runTomography(self):

    # pygimli.physics.ert.estimateError(data, relativeError=0.03, 
    #                                   absoluteUError=None, 
    #                                   absoluteError=0, 
    #                                   absoluteCurrent=0.1)
    # Estimate relative error based on relative and absolute parts.
    # Parameters:
    #  relativeError (float [0.03]) – relative error level in %/100 for u, R or rhoa
    #  absoluteUError (float [None]) – Absolute potential error in V. Needs ‘u’ values in data. Otherwise calculate them from ‘rhoa’, ‘k’ and absoluteCurrent if no ‘i’ given.
    #  absoluteError (float [0.0]) – Absolute data error in Ohm m. Needs ‘R’ or ‘rhoa’ values.
    #  absoluteCurrent (float [0.1]) – Current level in A for reconstruction for absolute potential V

        
            def runInversion():
                
                #正则化相关参数
                lam            = float(en4.get() )
                zWeight        = float(en5.get() )
                maxIter        = int(  en6.get() )
                absoluteUError = float(en7.get() )
                relativeError  = float(en8.get() )
                
                self.data_pg['err'] = ert.estimateError(self.data_pg, 
                                                        absoluteUError = absoluteUError, 
                                                        relativeError  = relativeError )
                #反演开始
                self.mod = self.mgr.invert(data    = self.data_pg, 
                                           mesh    = self.tomoMesh, 
                                           lam     = lam, 
                                           zWeight = zWeight, 
                                           maxIter = maxIter,
                                           verbose = True )

                self.fig_tomography.clf()
                self.ax_tomography = self.fig_tomography.add_subplot(111)
                
                self.max_invmod = max(self.mod)*0.8
                self.min_invmod = min(self.mod)*1.2
                
                #绘制反演结果                
                self.mgr.showResult(self.mod,
                                    cMin=self.min_invmod, 
                                    cMax=self.max_invmod, 
                                    cMap=self.colormap, 
                                    logScale=True, 
                                    showMesh=True, 
                                    ax = self.ax_tomography)
                
                #设置
                self.ax_tomography.set_xlabel('X (m)')
                self.ax_tomography.set_ylabel('Elevation (m)')
                self.ax_tomography.set_title(self.pickname)
                self.ax_tomography.set_aspect("equal")
                self.ax_tomography.spines['right'].set_visible(True)
                self.ax_tomography.spines['top'].set_visible(True)
                self.ax_tomography.yaxis.set_ticks_position('left')
                self.ax_tomography.xaxis.set_ticks_position('bottom')                
                self.fig_tomography.canvas.draw()
                plt.close()
        
            #反演弹出参数设置界面
            tomoWindow = Toplevel(self)
            tomoWindow.title('invert parameter')
            tomoWindow.configure()
            tomoWindow.geometry("300x200+1100+230")
            tomoWindow.resizable(0,0)

            #反演参数设置
            lb4 = Label(tomoWindow,text="lam      ") 
            lb5 = Label(tomoWindow,text="zWeight  ") 
            lb6 = Label(tomoWindow,text="maxIter  ") 
            lb7 = Label(tomoWindow,text="absUError") 
            lb8 = Label(tomoWindow,text="addError ") 
                   
            en4 = Entry(tomoWindow,width=25)   
            en5 = Entry(tomoWindow,width=25)   
            en6 = Entry(tomoWindow,width=25) 
            en7 = Entry(tomoWindow,width=25)   
            en8 = Entry(tomoWindow,width=25) 
            
            lb4.grid(row=4,column=0,padx=5,pady=5,sticky="W")	
            lb5.grid(row=5,column=0,padx=5,pady=5,sticky="W")	
            lb6.grid(row=6,column=0,padx=5,pady=5,sticky="W")	
            lb7.grid(row=7,column=0,padx=5,pady=5,sticky="W")	
            lb8.grid(row=8,column=0,padx=5,pady=5,sticky="W")	
           
            en4.grid(row=4,column=1,padx=5,pady=5,sticky="W")	
            en5.grid(row=5,column=1,padx=5,pady=5,sticky="W")	
            en6.grid(row=6,column=1,padx=5,pady=5,sticky="W")	
            en7.grid(row=7,column=1,padx=5,pady=5,sticky="W")	
            en8.grid(row=8,column=1,padx=5,pady=5,sticky="W")	
            
            #设置默认值   
            en4.insert(0, 20.0)      
            en5.insert(0, 0.20)
            en6.insert(0, 30  )
            en7.insert(0, 1e-5)
            en8.insert(0, 0.01)
                       
            bt = Button(tomoWindow, text = "runInversion", command = runInversion)
            bt.grid(row = 9, column = 0, columnspan = 4)
            
            tomoWindow.tkraise()
                    
            
    def reDraw(self):

        def reDrawVp():                   
            
            #最小最大resistivity
            self.minR     = float(en1.get())
            self.maxR     = float(en2.get())            
            #显示网格
            showMesh = int(  en3.get())            
            #最小最大y坐标
            self.yy1       = float(en4.get())
            self.yy2       = float(en5.get())
                     
            self.fig_tomography.clf()
            self.ax_tomography = self.fig_tomography.add_subplot(111)
                
            modelPD = self.mgr.paraModel(self.mod)
            if showMesh >= 1:
                pg.show(self.mgr.paraDomain, modelPD, 
                        logScale = True, 
                        cMin = self.minR, 
                        cMax = self.maxR, 
                        cMap = self.colormap, 
                        label='Resistivity (Ωm)', 
                        ax = self.ax_tomography, 
                        showMesh = True)
            else:
                pg.show(self.mgr.paraDomain, modelPD, 
                        logScale = True, 
                        cMin = self.minR, 
                        cMax = self.maxR, 
                        cMap = self.colormap, 
                        label='Resistivity (Ωm)', 
                        ax = self.ax_tomography)

            self.ax_tomography.set_ylim(self.yy1,self.yy2)
            self.ax_tomography.set_xlabel('X (m)')
            self.ax_tomography.set_ylabel('Z (m)')  
            self.ax_tomography.set_title(self.pickname)   
            self.ax_tomography.set_aspect("equal")
            self.ax_tomography.spines['right'].set_visible(True)
            self.ax_tomography.spines['top'].set_visible(True)
            self.ax_tomography.yaxis.set_ticks_position('left')
            self.ax_tomography.xaxis.set_ticks_position('bottom')
            self.fig_tomography.canvas.draw()           
            plt.close()

        drawhWindow = Toplevel(self)
        drawhWindow.title('reDraw')
        drawhWindow.configure()
        drawhWindow.geometry("300x210+1100+430")
        drawhWindow.resizable(1,1)

        lb1 = Label(drawhWindow,text="minR(Ωm)")  
        lb2 = Label(drawhWindow,text="maxR(Ωm)") 
        lb3 = Label(drawhWindow,text="showMesh")      
        lb4 = Label(drawhWindow,text="ymin")      
        lb5 = Label(drawhWindow,text="ymax")      

        en1 = Entry(drawhWindow,width=25)     
        en2 = Entry(drawhWindow,width=25)   
        en3 = Entry(drawhWindow,width=25)   
        en4 = Entry(drawhWindow,width=25)   
        en5 = Entry(drawhWindow,width=25)   
 

        lb1.grid(row=1,column=0,padx=5,pady=5,sticky="W")	
        lb2.grid(row=2,column=0,padx=5,pady=5,sticky="W")	
        lb3.grid(row=3,column=0,padx=5,pady=5,sticky="W")	
        lb4.grid(row=4,column=0,padx=5,pady=5,sticky="W")	
        lb5.grid(row=5,column=0,padx=5,pady=5,sticky="W")	
   
        en1.grid(row=1,column=1,padx=5,pady=5,sticky="W")	
        en2.grid(row=2,column=1,padx=5,pady=5,sticky="W")	
        en3.grid(row=3,column=1,padx=5,pady=5,sticky="W")	
        en4.grid(row=4,column=1,padx=5,pady=5,sticky="W")	     
        en5.grid(row=5,column=1,padx=5,pady=5,sticky="W")	


        #设置默认参数
        en1.insert(0, int(self.min_invmod)       )  
        en2.insert(0, int(self.max_invmod)       )
        en3.insert(0, 0                          )
        en4.insert(0, int(self.y1-0.8*self.thick))
        en5.insert(0, int(self.y2+2)             )
  
        #按钮
        bt = Button(drawhWindow, text = "reDraw", command = reDrawVp)
        bt.grid(row = 6, column = 0, columnspan = 4)
    
        drawhWindow.tkraise()
       
    def zoomplus(self):

        def LargeMap():                   
            
            #最小最大速度
            minR     = float(en1.get())
            maxR     = float(en2.get())
            #显示网格
            showMesh = int(en3.get())
            #最小最大y坐标
            y1       = float(en4.get())
            y2       = float(en5.get())
            #
            width    = int(en6.get())
            height   = int(en7.get())
            #
            saveit   = int(en8.get())

            
            self.pgWindow = Toplevel(self)
            self.pgWindow.geometry()  
            self.pgWindow.title('Zoom')
            frame = Frame(self.pgWindow)
            frame.grid(row = 0, column = 0)
            fig_large = plt.figure(figsize = (width, height) )
            canvas = FigureCanvasTkAgg(fig_large, frame)
            canvas.draw()
            toolbar = NavigationToolbar2Tk(canvas, frame)
            toolbar.update()
            canvas._tkcanvas.pack(fill='both')
            ax_large = fig_large.add_subplot(111)
            
            modelPD = self.mgr.paraModel(self.mod)
            if showMesh >= 1:
                pg.show(self.mgr.paraDomain, modelPD, 
                        logScale = True, 
                        cMin = minR, 
                        cMax = maxR, 
                        cMap = self.selected_value, 
                        ax = ax_large, 
                        label='Resistivity (Ωm)', 
                        fontsize=20,
                        showMesh = True)
            else:
                pg.show(self.mgr.paraDomain, modelPD, 
                        logScale = True, 
                        cMin = minR, 
                        cMax = maxR, 
                        cMap = self.selected_value,
                        ax = ax_large, 
                        label='Resistivity (Ωm)',
                        fontsize=20)
             
            ax_large.set_ylim(y1,y2)
            ax_large.set_xlabel('X (m)')
            ax_large.set_ylabel('Z (m)')
            ax_large.set_title(self.pickname)            
            ax_large.set_aspect("equal")
            ax_large.spines['right'].set_visible(True)
            ax_large.spines['top'].set_visible(True)
            ax_large.yaxis.set_ticks_position('left')
            ax_large.xaxis.set_ticks_position('bottom')
            fig_large.canvas.draw()
            self.pgWindow.tkraise() 
            
            if saveit >= 1:
                
                plt.gcf()  
                print(self.pickFileName)
                file_name, file_extension = os.path.splitext(os.path.basename(self.pickFileName))
                figname=self.initial_dir+'/'+file_name+'.jpg'
                print(figname)                
                plt.savefig(figname,dpi=1200)

            plt.close()
            
        
        def CloseLargeMap():
            
            self.pgWindow.destroy()
            
            
        drawhWindow = Toplevel(self)
        drawhWindow.title('LargeMap')
        drawhWindow.configure()
        drawhWindow.geometry("300x340+1500+430")
        drawhWindow.resizable(1,1)

        lb1 = Label(drawhWindow,text="minR(Ωm)")  
        lb2 = Label(drawhWindow,text="maxR(Ωm)") 
        lb3 = Label(drawhWindow,text="showMesh")    
        lb4 = Label(drawhWindow,text="ymin    ")      
        lb5 = Label(drawhWindow,text="ymax    ")    
        lb6 = Label(drawhWindow,text="width   ")      
        lb7 = Label(drawhWindow,text="height  ")    
        lb8 = Label(drawhWindow,text="savefig ")  
        lb9 = Label(drawhWindow,text="colormap")

        en1 = Entry(drawhWindow)     
        en2 = Entry(drawhWindow)   
        en3 = Entry(drawhWindow)   
        en4 = Entry(drawhWindow)   
        en5 = Entry(drawhWindow)   
        en6 = Entry(drawhWindow) 
        en7 = Entry(drawhWindow)   
        en8 = Entry(drawhWindow)   
        values = ('jet', 'jet_r', 'seismic', 'seismic_r','viridis', 'viridis_r', 'rainbow', 'rainbow_r',  
                  'hot', 'hot_r', 'hsv', 'hsv_r', 'bwr', 'bwr_r', 'cividis', 'cividis_r', 
                  'Accent', 'Accent_r', 'Blues', 'Blues_r', 'BrBG', 'BrBG_r', 'BuGn', 'BuGn_r', 
                  'BuPu', 'BuPu_r', 'CMRmap', 'CMRmap_r', 'Dark2', 'Dark2_r', 'GnBu', 'GnBu_r', 
                  'Grays', 'Greens', 'Greens_r', 'Greys', 'Greys_r', 'OrRd', 'OrRd_r', 
                  'Oranges', 'Oranges_r', 'PRGn', 'PRGn_r', 'Paired', 'Paired_r',
                  'Pastel1', 'Pastel1_r', 'Pastel2', 'Pastel2_r', 'PiYG', 'PiYG_r', 
                  'PuBu', 'PuBuGn', 'PuBuGn_r', 'PuBu_r', 'PuOr', 'PuOr_r', 'PuRd', 'PuRd_r', 
                  'Purples', 'Purples_r', 'RdBu', 'RdBu_r', 'RdGy', 'RdGy_r', 'RdPu', 'RdPu_r', 
                  'RdYlBu', 'RdYlBu_r', 'RdYlGn', 'RdYlGn_r', 'Reds', 'Reds_r', 'Set1', 'Set1_r', 
                  'Set2', 'Set2_r', 'Set3', 'Set3_r', 'Spectral', 'Spectral_r', 'Wistia', 'Wistia_r', 
                  'YlGn', 'YlGnBu', 'YlGnBu_r', 'YlGn_r', 'YlOrBr', 'YlOrBr_r', 'YlOrRd', 'YlOrRd_r', 
                  'afmhot', 'afmhot_r', 'autumn', 'autumn_r', 'binary', 'binary_r', 'bone', 'bone_r', 
                  'brg', 'brg_r', 'cool', 'cool_r', 'coolwarm', 
                  'coolwarm_r', 'copper', 'copper_r', 'cubehelix', 'cubehelix_r', 'flag', 'flag_r', 'gist_earth', 
                  'gist_earth_r', 'gist_gray', 'gist_gray_r', 'gist_grey', 'gist_heat', 'gist_heat_r', 'gist_ncar', 
                  'gist_ncar_r', 'gist_rainbow', 'gist_rainbow_r', 'gist_stern', 'gist_stern_r', 'gist_yarg', 
                  'gist_yarg_r', 'gist_yerg', 'gnuplot', 'gnuplot2', 'gnuplot2_r', 'gnuplot_r', 'gray', 'gray_r', 
                  'grey', 'inferno', 'inferno_r', 'magma', 'magma_r',
                  'nipy_spectral', 'nipy_spectral_r', 'ocean', 'ocean_r', 'pink', 'pink_r', 'plasma', 'plasma_r', 'prism',
                  'prism_r', 'spring', 'spring_r', 'summer', 'summer_r', 
                  'tab10', 'tab10_r', 'tab20', 'tab20_r', 'tab20b', 'tab20b_r', 'tab20c', 'tab20c_r', 'terrain',
                  'terrain_r', 'turbo', 'turbo_r', 'twilight', 'twilight_r', 'twilight_shifted', 'twilight_shifted_r',
                  'winter', 'winter_r')  
        combobox = ttk.Combobox(drawhWindow, values=values) 
        
        lb1.grid(row=1,  column=0,padx=5,pady=5,sticky="W")	
        lb2.grid(row=2,  column=0,padx=5,pady=5,sticky="W")	
        lb3.grid(row=3,  column=0,padx=5,pady=5,sticky="W")	
        lb4.grid(row=4,  column=0,padx=5,pady=5,sticky="W")	
        lb5.grid(row=5,  column=0,padx=5,pady=5,sticky="W")	
        lb6.grid(row=6,  column=0,padx=5,pady=5,sticky="W")
        lb7.grid(row=7,  column=0,padx=5,pady=5,sticky="W")	
        lb8.grid(row=8,  column=0,padx=5,pady=5,sticky="W")	
        lb9.grid(row=9,  column=0,padx=5,pady=5,sticky="W")	
        
        en1.grid(row=1,  column=1,padx=5,pady=5,sticky="W")	
        en2.grid(row=2,  column=1,padx=5,pady=5,sticky="W")	
        en3.grid(row=3,  column=1,padx=5,pady=5,sticky="W")	
        en4.grid(row=4,  column=1,padx=5,pady=5,sticky="W")	     
        en5.grid(row=5,  column=1,padx=5,pady=5,sticky="W")	
        en6.grid(row=6,  column=1,padx=5,pady=5,sticky="W")	
        en7.grid(row=7,  column=1,padx=5,pady=5,sticky="W")	
        en8.grid(row=8,  column=1,padx=5,pady=5,sticky="W")	
        combobox.grid(row=9,column=1,padx=5,pady=5,sticky="W")
           
        #设置默认参数
        en1.insert(0,  int(self.minR)       )      
        en2.insert(0,  int(self.maxR)       )
        en3.insert(0,  0                    )
        en4.insert(0,  int(self.yy1)        )
        en5.insert(0,  int(self.yy2)        )
        en6.insert(0,  int(2*self.figsize_w))
        en7.insert(0,  int(2*self.figsize_h))
        en8.insert(0,  0                    )
        
        default_value = self.colormap
        combobox.current(combobox['values'].index(default_value))
        
        self.selected_value = self.colormap
        
        def on_select(event):  
            self.selected_value = combobox.get()  
                 
        combobox.bind("<<ComboboxSelected>>", on_select)  
                    
          
        #按钮
        bt = Button(drawhWindow, text = "Draw", command = LargeMap)
        bt.grid(row = 10, column = 0, columnspan = 1)
        
        bt = Button(drawhWindow, text = "close", command = CloseLargeMap)
        bt.grid(row = 10, column = 2, columnspan = 1)
    
        drawhWindow.tkraise()
        
        

    def showFit(self):
        
        obs_data = self.data_pg['rhoa']
        inv_data = self.mgr.inv.response
        lendata  = len(obs_data)
        error=100*sum(abs(obs_data-inv_data)/obs_data)/lendata

        self.fig_data.clf()
        
        ax1= self.fig_data.add_subplot(1,2,1)        
        ax2= self.fig_data.add_subplot(1,2,2)     
        
        minR=min(self.data_pg['rhoa'])
        maxR=max(self.data_pg['rhoa'])
        
        self.mgr.showData(data=self.data_pg,          
                          label='measured data (Ωm)',     
                          cMin = minR, 
                          cMax = maxR, 
                          cMap = self.colormap, 
                          ax=ax1)
        
        self.mgr.showData(data=self.mgr.inv.response, 
                          label='response (Ωm)'+', relative error: '+f"{round(error*10)/10}"+'%',
                          cMin = minR, 
                          cMax = maxR, 
                          cMap = self.colormap, 
                          ax=ax2)
        
        ax1.set_xlabel("X (m)")
        ax2.set_xlabel("X (m)")         
                      
        #
        self.fig_data.canvas.draw()
        
        plt.close()
       

    
#程序结束  
if __name__ == "__main__":
    app = ResTomo()
    app.mainloop()


