# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Belgii_s_Bounce_Box.webp

Name: fm1-Belgii_s_Bounce_Box
Version: 1.0.1
Release: 1%{?dist}
Summary: A hardbounce generator: a pumping, 909-like trance kick on the beat and a two-oscillator bass with FM on the offbeat, 145 to 180 BPM. Shape both sounds, each with its own effects, program patterns in the step sequencer and export the sounds as WAV files over USB.
License: MPL-2.0
URL: https://github.com/belgiimaus/bounce-box
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/belgiibouncebox-1.0.1.fwsc

%description
A hardbounce generator: a pumping, 909-like trance kick on the beat and a two-oscillator bass with FM on the offbeat, 145 to 180 BPM. Shape both sounds, each with its own effects, program patterns in the step sequencer and export the sounds as WAV files over USB.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Sat Jan 02 2027 Yann Collette <ycollette.nospam@free.fr> - 1.0.1-1
- update to Sat Jan 02 2027-1