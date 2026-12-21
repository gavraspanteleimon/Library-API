from rest_framework.permissions import BasePermission , SAFE_METHODS
 # base class + read only methods (get, head , options)

class IsAdminOrReadOnly(BasePermission): #our own guard

    def has_permission(self,request,view): #called on every request

        if request.method in SAFE_METHODS:  # GET/HEAD/OPTIONS = just reading
            return True  # everyone may read
        
        return request.user.is_staff  # only staff may create/edit/delete
