#define _POSIX_C_SOURCE 200809L
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
#include <sys/wait.h>
#include <string.h>
#include <limits.h>
#include <signal.h>
#include <sys/ioctl.h>
#include <sys/select.h>
#include <errno.h>
static void culture_line(const char *line,int color,int specimen,int wordmark){
 if(!color){puts(line);return;}
 const char *block=strstr(line,"█");
 size_t length=strlen(line);
 size_t split=block?(size_t)(block-line):(length<36?length:36);
 printf("\033[38;5;%dm",specimen);
 fwrite(line,1,split,stdout);
 printf("\033[38;5;%dm%s\033[0m\n",wordmark,line+split);
}
static void banner(void){
 const int color=isatty(STDOUT_FILENO)&&!getenv("NO_COLOR");
 if(color) fputs("\033[38;5;118m",stdout);
 culture_line("             .  *    .                          S P E C I M E N   / /   0 0 1",color,201,154);
 culture_line("        .    :   _/        o                    . . .  B I O H A Z A R D   C U L T U R E  . . .",color,165,201);
 culture_line("      o  \\_..|_.-(_     .            ████   ███  ████   ███   ████ █████ █████ █████  ████  ███ ",color,201,193);
 culture_line("          .-~o@@@o~-._/  *           █   █ █   █ █   █ █   █ █       █     █     █   █     █   █",color,207,192);
 culture_line("       __/%%@@@O@@@%%\\__.            █   █ █   █ █   █ █   █ █       █     █     █   █     █   █",color,201,154);
 culture_line("    .-~  /%@O*@@@*O@%\\  ~-.          ████  █████ ████  █████  ███    █     █     █   █     █████",color,154,154);
 culture_line("     _.-{@@*o%%%%%o*@@}-._           █     █   █ █ █   █   █     █   █     █     █   █     █   █",color,118,118);
 culture_line("    /   |@O%@#   #@%O@|   \\          █     █   █ █  █  █   █     █   █     █     █   █     █   █",color,154,112);
 culture_line("   o   /|@@@#( @ )#@@@|\\   o         █     █   █ █   █ █   █ ████   █   █████   █   ████  █   █",color,118,76);
 culture_line("      / '%%@@#   #@@%%' \\                         D I G I T A L   P A T H O L O G Y",color,201,154);
 culture_line("     :   \\@O*%O%*O@/   :               -----------------------------------------------------------",color,165,201);
 culture_line("    .      'o@@@@@o'      .                 PARASITICA // BIOHAZARD CULTURE",color,201,201);
 culture_line("       _.-/  /|%|\\  \\-._                           GLITCHBYTE PHANTOM LABS / v1.1.0",color,207,154);
 culture_line("     _~  / _/ |@| \\_ \\  ~_",color,165,201);
 culture_line("        o /   :%:   \\ o                           ~ Every specimen tells a story. ~",color,201,154);
 culture_line("         .    |o|    .",color,201,201);
 culture_line("         *     :      *                    [ DISCOVERY ]  [ CULTURE ]  [ TREASURE ]",color,201,154);
 culture_line("               .",color,201,201);
 if(color) fputs("\033[0m",stdout);
}
typedef struct { int color; const char *label; const char *detail; } Study;
static int study_color(void){return isatty(STDOUT_FILENO)&&!getenv("NO_COLOR");}
static void study_heading(int color,const char *title,int width){
 if(study_color())printf("\033[1;38;5;%dm%-*s\033[0m",color,width,title);
 else printf("%-*s",width,title);
}
static void study_cell(Study item,int width){
 if(study_color())printf("\033[1;38;5;%dm%-20s\033[0m \033[38;5;121m%-*s\033[0m",item.color,item.label,width-21,item.detail);
 else printf("%-20s %-*s",item.label,width-21,item.detail);
}
static void study_rule(int width){
 if(study_color())fputs("\033[38;5;76m",stdout);
 fputs("  ",stdout);for(int j=0;j<width;j++)putchar('-');puts("");
 if(study_color())fputs("\033[0m",stdout);
}
static void menu(void){
 const Study left[]={
  {154,"[01] BIOCULTURE","Deep sea / bioluminescence"},
  {154,"[02] MYCELIUM","Fungi / species taxonomy"},
  {154,"[03] GENOME","Ecology / evolution"},
  {220,"[04] BIOSPHERE","Geology / earthquakes"},
  {220,"[05] PULSE","NASA / planetary science"},
  {220,"[06] ARCHIVE","Fossils / encyclopedia"},
  {201,"[07] MUTATION","Mathematical cellular art"},
  {201,"[08] BIOPRESS","HTML catalogs / magazines"},
  {201,"[09] TREASURE","Saved science discoveries"},
  {154,"[10] RECIPE LAB","78 beginner activities"}
 };
 const Study right[]={
  {154,"[11] INCUBATOR","Illustrated HTML cockpit"},
  {220,"[12] LAB DOCTOR","Local files / version"},
  {154,"[13] BIOWORLD","Global biodiversity"},
  {220,"[14] BIOHEALTH","Anatomy / health literacy"},
  {201,"[15] BIOCOMPUTE","Computing / bioinformatics"},
  {220,"[16] BIOWAR HISTORY","Treaties / bioethics"},
  {201,"[17] RED OCTOBER","Digital history / ethics"},
  {154,"[18] XENOCULTURE","Astrobiology / ocean worlds"},
  {154,"[19] NEUROCULTURE","Neurons / memory / perception"},
  {220,"[20] CRYOCULTURE","Polar ecology / cryosphere"}
 };
 struct winsize ws={0};
 int cols=isatty(STDOUT_FILENO)&&ioctl(STDOUT_FILENO,TIOCGWINSZ,&ws)==0?ws.ws_col:0;
 int wide=cols>=110,width=wide?((cols>170?170:cols)-5)/2:52;
 int total=wide?2*width+3:width;
 puts("");fputs("  ",stdout);study_heading(154,"PARASITICA // SPECIALIST STUDY DECK",width);puts("");
 if(study_color())fputs("\033[1;38;5;201m",stdout);
 puts("  20 MODULES  /  49 TOPICS  /  78 RECIPES");
 if(study_color())fputs("\033[0m",stdout);
 study_rule(total);
 size_t nl=sizeof left/sizeof left[0],nr=sizeof right/sizeof right[0];
 if(wide){
  fputs("  ",stdout);study_heading(154,"MODULES 01-10",width);fputs(" | ",stdout);study_heading(118,"MODULES 11-20",width);puts("");
  for(size_t i=0;i<nl;i++){
   fputs("  ",stdout);study_cell(left[i],width);
   if(i<nr){fputs(" | ",stdout);study_cell(right[i],width);}
   puts("");
  }
 }else{
  fputs("  ",stdout);study_heading(154,"MODULES 01-10",width);puts("");
  for(size_t i=0;i<nl;i++){fputs("  ",stdout);study_cell(left[i],width);puts("");}
  study_rule(total);
  fputs("  ",stdout);study_heading(118,"MODULES 11-20",width);puts("");
  for(size_t i=0;i<nr;i++){fputs("  ",stdout);study_cell(right[i],width);puts("");}
 }
 study_rule(total);
 fputs("  ",stdout);study_cell((Study){245,"[00] DISCONNECT","Exit the study deck"},width);puts("");
}

static volatile sig_atomic_t menu_resized=0;
static void resize_menu_signal(int sig){(void)sig;menu_resized=1;}
static void menu_prompt(void){
 menu();fputs("\n  specimen> ",stdout);fflush(stdout);
}
static char *read_menu_line(char *input,int size){
 if(!isatty(STDIN_FILENO)||!isatty(STDOUT_FILENO)){
  menu_prompt();return fgets(input,size,stdin);
 }
 sigset_t winch,oldmask,waitmask;
 struct sigaction action={0},previous={0};
 sigemptyset(&winch);sigaddset(&winch,SIGWINCH);
 if(sigprocmask(SIG_BLOCK,&winch,&oldmask)!=0){
  menu_prompt();return fgets(input,size,stdin);
 }
 action.sa_handler=resize_menu_signal;sigemptyset(&action.sa_mask);
 if(sigaction(SIGWINCH,&action,&previous)!=0){
  sigprocmask(SIG_SETMASK,&oldmask,NULL);
  menu_prompt();return fgets(input,size,stdin);
 }
 waitmask=oldmask;sigdelset(&waitmask,SIGWINCH);
 menu_resized=0;
 char *result=NULL;
 menu_prompt();
 for(;;){
  if(menu_resized){
   menu_resized=0;
   /* Clear only the visible display, not terminal scrollback. */
   fputs("\033[2J\033[H",stdout);
   banner();menu_prompt();
  }
  fd_set ready;FD_ZERO(&ready);FD_SET(STDIN_FILENO,&ready);
  int status=pselect(STDIN_FILENO+1,&ready,NULL,NULL,NULL,&waitmask);
  if(status<0&&errno==EINTR)continue;
  if(status<=0)break;
  result=fgets(input,size,stdin);break;
 }
 sigaction(SIGWINCH,&previous,NULL);
 sigprocmask(SIG_SETMASK,&oldmask,NULL);
 return result;
}

int main(void){
 setvbuf(stdin,NULL,_IONBF,0);
 char path[PATH_MAX],engine[PATH_MAX+32],input[64];ssize_t n=readlink("/proc/self/exe",path,sizeof path-1);
 if(n<0){perror("readlink");return 1;}path[n]='\0';char *slash=strrchr(path,'/');if(!slash)return 1;*slash='\0';
 snprintf(engine,sizeof engine,"%s/engine.py",path);
 const char *modes[]={"","search","search","search","search","search","search","simulation","biopress","vault","recipes","serve","doctor","search","search","search","search","search","search","search","search"};
 const char *chambers[]={"","BIOCULTURE","MYCELIUM","GENOME","BIOSPHERE","PULSE","ARCHIVE","","","","","","","BIOWORLD","BIOHEALTH","BIOCOMPUTE","BIOWAR HISTORY","RED OCTOBER","XENOCULTURE","NEUROCULTURE","CRYOCULTURE"};
 banner();
 for(;;){
  if(!read_menu_line(input,sizeof input))break;
  char *end;long choice=strtol(input,&end,10);if(end==input||choice<0||choice>20){puts("Choose 00-20.");continue;}if(!choice)break;
  pid_t pid=fork();
  if(pid==0){if(choice<=6 || choice>=13)execlp("python3","python3",engine,modes[choice],"--chamber",chambers[choice],(char*)NULL);
  else {execlp("python3","python3",engine,modes[choice],(char*)NULL);}perror("python3");_exit(127);}
  if(pid<0){perror("fork");continue;}int status;
  /* Let the child handle Ctrl+C while keeping this menu available. */
  struct sigaction ignore={0}, old={0};ignore.sa_handler=SIG_IGN;sigaction(SIGINT,&ignore,&old);
  waitpid(pid,&status,0);sigaction(SIGINT,&old,NULL);
 }
 return 0;
}
